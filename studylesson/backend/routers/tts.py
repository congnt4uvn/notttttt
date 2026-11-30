from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from backend.services import tts_service

router = APIRouter(prefix="/api/tts", tags=["tts"])


class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=500)
    voice: str = tts_service.DEFAULT_VOICE
    rate: str = Field(default=tts_service.DEFAULT_RATE, pattern=r"^[+-]\d{1,2}%$")


class TTSResponse(BaseModel):
    hash: str
    url: str


@router.post("", response_model=TTSResponse)
async def create_tts(body: TTSRequest):
    text = body.text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Text is empty")
    if body.voice not in tts_service.VOICES:
        raise HTTPException(status_code=400, detail="Unsupported voice")
    try:
        audio_hash = await tts_service.get_or_create_audio(text, body.voice, body.rate)
    except tts_service.TTSError:
        raise HTTPException(status_code=502, detail="Text-to-speech service failed")
    return TTSResponse(hash=audio_hash, url=f"/api/tts/audio/{audio_hash}.mp3")


@router.get("/audio/{audio_hash}.mp3")
def get_audio(audio_hash: str):
    path = tts_service.audio_path(audio_hash)
    if path is None:
        raise HTTPException(status_code=404, detail="Audio not found")
    return FileResponse(path, media_type="audio/mpeg")
