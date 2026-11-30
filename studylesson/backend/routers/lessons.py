from fastapi import APIRouter, HTTPException, Query

from backend.schemas import Lesson, LessonSummary, LevelInfo
from backend.services import lesson_service

router = APIRouter(prefix="/api", tags=["lessons"])


@router.get("/levels", response_model=list[LevelInfo])
def get_levels():
    return lesson_service.list_levels()


@router.get("/lessons", response_model=list[LessonSummary])
def get_lessons(level: str | None = Query(default=None, max_length=2)):
    normalized = None
    if level:
        normalized = lesson_service.normalize_level(level)
        if normalized is None:
            raise HTTPException(status_code=400, detail="Invalid level")
    return lesson_service.list_lessons(normalized)


@router.get("/lessons/{lesson_id}", response_model=Lesson)
def get_lesson(lesson_id: str):
    lesson = lesson_service.get_lesson(lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return lesson
