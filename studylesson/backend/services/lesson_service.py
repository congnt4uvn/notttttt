import json
import logging
import re
from functools import lru_cache

from backend.config import LESSONS_DIR
from backend.schemas import Lesson, LessonSummary, LevelInfo

LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]
ID_PATTERN = re.compile(r"^[a-z0-9-]+$")

logger = logging.getLogger(__name__)


def normalize_level(level: str) -> str | None:
    level = level.upper()
    return level if level in LEVELS else None


@lru_cache(maxsize=1)
def _load_all() -> dict[str, Lesson]:
    lessons: dict[str, Lesson] = {}
    for path in sorted(LESSONS_DIR.glob("*/*.json")):
        try:
            lesson = Lesson.model_validate(json.loads(path.read_text(encoding="utf-8")))
        except (ValueError, OSError) as exc:
            logger.warning("Skipping invalid lesson file %s: %s", path, exc)
            continue
        if not ID_PATTERN.match(lesson.id) or lesson.level not in LEVELS:
            logger.warning("Skipping lesson with invalid id/level: %s", path)
            continue
        lessons[lesson.id] = lesson
    return lessons


def reload_lessons() -> None:
    _load_all.cache_clear()


def _sort_key(lesson: Lesson) -> tuple[int, int]:
    return LEVELS.index(lesson.level), lesson.order


def list_levels() -> list[LevelInfo]:
    counts = {level: 0 for level in LEVELS}
    for lesson in _load_all().values():
        counts[lesson.level] += 1
    return [LevelInfo(level=lv, lesson_count=n) for lv, n in counts.items() if n > 0]


def list_lessons(level: str | None = None) -> list[LessonSummary]:
    lessons = sorted(_load_all().values(), key=_sort_key)
    if level:
        lessons = [lesson for lesson in lessons if lesson.level == level]
    return [LessonSummary.model_validate(lesson.model_dump()) for lesson in lessons]


def get_lesson(lesson_id: str) -> Lesson | None:
    if not ID_PATTERN.match(lesson_id):
        return None
    return _load_all().get(lesson_id)
