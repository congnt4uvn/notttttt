from typing import Annotated, Literal, Union

from pydantic import BaseModel, Field


class VocabularyItem(BaseModel):
    word: str
    phonetic: str = ""
    meaning: str = ""
    example: str = ""


class ConversationLine(BaseModel):
    speaker: str
    text: str


class SentenceItem(BaseModel):
    text: str
    meaning: str = ""


class GrammarPoint(BaseModel):
    title: str
    explanation: str = ""
    examples: list[SentenceItem] = []


class MultipleChoiceExercise(BaseModel):
    type: Literal["multiple_choice"]
    question: str
    options: list[str]
    answer: int


class FillBlankExercise(BaseModel):
    type: Literal["fill_blank"]
    question: str
    answer: str


Exercise = Annotated[
    Union[MultipleChoiceExercise, FillBlankExercise], Field(discriminator="type")
]


class LessonSummary(BaseModel):
    id: str
    level: str
    order: int
    title: str
    description: str = ""


class Lesson(LessonSummary):
    vocabulary: list[VocabularyItem] = []
    conversation: list[ConversationLine] = []
    sentences: list[SentenceItem] = []
    grammar: list[GrammarPoint] = []
    exercises: list[Exercise] = []
    pass_score: int = 70


class LevelInfo(BaseModel):
    level: str
    lesson_count: int
