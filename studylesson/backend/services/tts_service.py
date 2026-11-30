import asyncio
import hashlib
import os
import re
import uuid
from pathlib import Path

import edge_tts
import truststore

from backend.config import AUDIO_CACHE_DIR

# Trust the OS certificate store so corporate TLS-inspection proxies work.
truststore.inject_into_ssl()

DEFAULT_VOICE = "en-US-AriaNeural"
VOICES = {
    "en-US-AriaNeural",
    "en-US-GuyNeural",
    "en-GB-SoniaNeural",
    "en-GB-RyanNeural",
}
DEFAULT_RATE = "+0%"
HASH_PATTERN = re.compile(r"^[a-f0-9]{40}$")


class TTSError(Exception):
    pass


def make_hash(text: str, voice: str, rate: str) -> str:
    return hashlib.sha1(f"{voice}|{rate}|{text}".encode("utf-8")).hexdigest()


def audio_path(audio_hash: str) -> Path | None:
    if not HASH_PATTERN.match(audio_hash):
        return None
    path = AUDIO_CACHE_DIR / f"{audio_hash}.mp3"
    return path if path.is_file() else None


async def _synthesize(text: str, voice: str, rate: str, dest: Path) -> None:
    await edge_tts.Communicate(text, voice, rate=rate).save(str(dest))


async def get_or_create_audio(text: str, voice: str, rate: str) -> str:
    audio_hash = make_hash(text, voice, rate)
    final_path = AUDIO_CACHE_DIR / f"{audio_hash}.mp3"
    if final_path.is_file():
        return audio_hash

    # Write to a temp file first so a failed/concurrent request never leaves a partial mp3.
    tmp_path = AUDIO_CACHE_DIR / f"{audio_hash}.{uuid.uuid4().hex}.tmp"
    try:
        await _synthesize(text, voice, rate, tmp_path)
        if not tmp_path.is_file() or tmp_path.stat().st_size == 0:
            raise TTSError("Empty audio generated")
        os.replace(tmp_path, final_path)
    except TTSError:
        raise
    except (edge_tts.exceptions.EdgeTTSException, OSError, asyncio.TimeoutError) as exc:
        raise TTSError(str(exc)) from exc
    finally:
        tmp_path.unlink(missing_ok=True)
    return audio_hash
