import asyncio
import logging
import re
import time
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

import truststore

## py -m pip install -r requirements.txt

## py .\app.py  

# Must run before edge_tts import so it trusts the OS cert store (corporate proxies).
truststore.inject_into_ssl()

import edge_tts  # noqa: E402
from fastapi import FastAPI, HTTPException  # noqa: E402
from fastapi.responses import FileResponse  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402
from gtts import gTTS  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402

# ---------------------------------------------------------------- config

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"
OUTPUT_DIR = BASE_DIR / "outputs"

MAX_TEXT_LENGTH = 5000
AUDIO_TTL_SECONDS = 3600
CLEANUP_INTERVAL_SECONDS = 600

LANGUAGES = [
    {"code": "vi-VN", "name": "Tiếng Việt"},
    {"code": "en-US", "name": "English (US)"},
    {"code": "en-GB", "name": "English (UK)"},
    {"code": "en-AU", "name": "English (Australia)"},
    {"code": "en-CA", "name": "English (Canada)"},
    {"code": "en-IN", "name": "English (India)"},
    {"code": "en-IE", "name": "English (Ireland)"},
    {"code": "en-NZ", "name": "English (New Zealand)"},
    {"code": "en-SG", "name": "English (Singapore)"},
    {"code": "en-PH", "name": "English (Philippines)"},
    {"code": "en-HK", "name": "English (Hong Kong)"},
    {"code": "en-ZA", "name": "English (South Africa)"},
    {"code": "en-KE", "name": "English (Kenya)"},
    {"code": "en-NG", "name": "English (Nigeria)"},
    {"code": "en-TZ", "name": "English (Tanzania)"},
]

# ---------------------------------------------------------------- schemas


class Language(BaseModel):
    code: str
    name: str


class Voice(BaseModel):
    id: str
    name: str
    gender: str
    language: str


class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=MAX_TEXT_LENGTH)
    voice: str
    rate: str = Field(default="+0%", pattern=r"^[+-]\d{1,3}%$")
    pitch: str = Field(default="+0Hz", pattern=r"^[+-]\d{1,3}Hz$")


class TTSResponse(BaseModel):
    audio_url: str
    filename: str


# ---------------------------------------------------------------- TTS service

_ALLOWED_LOCALES = {lang["code"] for lang in LANGUAGES}
_voices_cache: list[dict] | None = None

# Free Google Translate voices: voice id -> (locale, gTTS lang, gTTS tld, name). Rate/pitch are not supported.
_GTTS_VOICES = {
    "gtts-vi-VN": ("vi-VN", "vi", "com.vn", "Google"),
    "gtts-en-US": ("en-US", "en", "com", "Google US"),
    "gtts-en-GB": ("en-GB", "en", "co.uk", "Google UK"),
    "gtts-en-AU": ("en-AU", "en", "com.au", "Google Australia"),
    "gtts-en-CA": ("en-CA", "en", "ca", "Google Canada"),
    "gtts-en-IN": ("en-IN", "en", "co.in", "Google India"),
    "gtts-en-IE": ("en-IE", "en", "ie", "Google Ireland"),
    "gtts-en-ZA": ("en-ZA", "en", "co.za", "Google South Africa"),
    "gtts-en-NG": ("en-NG", "en", "com.ng", "Google Nigeria"),
}


async def _load_voices() -> list[dict]:
    global _voices_cache
    if _voices_cache is None:
        raw = await edge_tts.list_voices()
        _voices_cache = [
            {
                "id": v["ShortName"],
                "name": v["ShortName"].split("-", 2)[-1].removesuffix("Neural"),
                "gender": v["Gender"],
                "language": v["Locale"],
            }
            for v in raw
            if v["Locale"] in _ALLOWED_LOCALES
        ]
        _voices_cache += [
            {"id": vid, "name": name, "gender": "Standard", "language": locale}
            for vid, (locale, _, _, name) in _GTTS_VOICES.items()
        ]
    return _voices_cache


async def list_voices(language: str | None = None) -> list[dict]:
    voices = await _load_voices()
    if language:
        return [v for v in voices if v["language"] == language]
    return voices


async def is_valid_voice(voice_id: str) -> bool:
    return any(v["id"] == voice_id for v in await _load_voices())


async def synthesize(text: str, voice: str, rate: str, pitch: str) -> str:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid.uuid4().hex}.mp3"
    path = str(OUTPUT_DIR / filename)
    if voice in _GTTS_VOICES:
        _, lang, tld, _ = _GTTS_VOICES[voice]
        await asyncio.to_thread(lambda: gTTS(text, lang=lang, tld=tld).save(path))
    else:
        try:
            await edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(path)
        except edge_tts.exceptions.NoAudioReceived:
            # Some voices (e.g. vi-VN) get no audio from the service when rate/pitch are non-default.
            if (rate, pitch) == ("+0%", "+0Hz"):
                raise
            logger.warning("No audio for %s with rate=%s pitch=%s; retrying with defaults", voice, rate, pitch)
            await edge_tts.Communicate(text, voice).save(path)
    return filename


def cleanup_old_files() -> None:
    if not OUTPUT_DIR.exists():
        return
    cutoff = time.time() - AUDIO_TTL_SECONDS
    for f in OUTPUT_DIR.glob("*.mp3"):
        if f.stat().st_mtime < cutoff:
            f.unlink(missing_ok=True)


# ---------------------------------------------------------------- API

logger = logging.getLogger("tts")
AUDIO_NAME_RE = re.compile(r"^[0-9a-f]{32}\.mp3$")


async def _cleanup_loop():
    while True:
        cleanup_old_files()
        await asyncio.sleep(CLEANUP_INTERVAL_SECONDS)


@asynccontextmanager
async def lifespan(_: FastAPI):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    task = asyncio.create_task(_cleanup_loop())
    yield
    task.cancel()


app = FastAPI(title="Text to Audio", lifespan=lifespan)


@app.get("/api/languages", response_model=list[Language])
async def get_languages():
    return LANGUAGES


@app.get("/api/voices", response_model=list[Voice])
async def get_voices(language: str | None = None):
    try:
        return await list_voices(language)
    except Exception:
        logger.exception("Failed to load voices")
        raise HTTPException(status_code=502, detail="Could not load voices")


@app.post("/api/tts", response_model=TTSResponse)
async def text_to_speech(req: TTSRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Text must not be empty")
    try:
        if not await is_valid_voice(req.voice):
            raise HTTPException(status_code=400, detail="Unknown voice")
        filename = await synthesize(req.text, req.voice, req.rate, req.pitch)
    except HTTPException:
        raise
    except Exception:
        logger.exception("Synthesis failed")
        raise HTTPException(status_code=500, detail="Failed to generate audio")
    return TTSResponse(audio_url=f"/audio/{filename}", filename=filename)


@app.get("/audio/{filename}")
async def get_audio(filename: str):
    if not AUDIO_NAME_RE.fullmatch(filename):
        raise HTTPException(status_code=404, detail="Not found")
    path = OUTPUT_DIR / filename
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(path, media_type="audio/mpeg", filename=filename)


app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)