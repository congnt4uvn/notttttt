from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = BASE_DIR / "backend"
FRONTEND_DIR = BASE_DIR / "frontend"
DATA_DIR = BACKEND_DIR / "data"
LESSONS_DIR = DATA_DIR / "lessons"
PROGRESS_DIR = DATA_DIR / "progress"
AUDIO_CACHE_DIR = DATA_DIR / "audio_cache"

for _dir in (LESSONS_DIR, PROGRESS_DIR, AUDIO_CACHE_DIR):
    _dir.mkdir(parents=True, exist_ok=True)
