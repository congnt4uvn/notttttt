from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from backend.config import FRONTEND_DIR
from backend.routers import lessons, tts

app = FastAPI(title="Study English")

app.include_router(lessons.router)
app.include_router(tts.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}


# Mounted last so /api routes take precedence.
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
