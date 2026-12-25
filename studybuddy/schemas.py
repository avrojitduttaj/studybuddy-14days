from pydantic import BaseModel, Field, field_validator


class Flashcard(BaseModel):
    question: str = Field(description="A short, clear question for revision")
    answer: str = Field(description="A concise one-line answer")


class FlashcardSet(BaseModel):
    topic: str = Field(description="The topic covered by the flashcards")
    cards: list[Flashcard] = Field(description="List of generated flashcards")


class QuizQuestion(BaseModel):
    question: str = Field(description="A clear multiple-choice question")
    options: list[str] = Field(description="Exactly four distinct answer options")
    correct_index: int = Field(
        description="Zero-based index (0, 1, 2, or 3) of the correct option"
    )
    explanation: str = Field(
        description="A brief one-line explanation of why the correct option is right"
    )

    @field_validator("options")
    @classmethod
    def check_four_options(cls, value: list[str]) -> list[str]:
        if len(value) != 4:
            raise ValueError(f"Expected exactly 4 options, got {len(value)}")
        return value

    @field_validator("correct_index")
    @classmethod
    def check_index_bounds(cls, value: int) -> int:
        if not (0 <= value <= 3):
            raise ValueError(f"correct_index must be between 0 and 3, got {value}")
        return value


class QuizSet(BaseModel):
    topic: str = Field(description="The topic covered by the quiz")
    questions: list[QuizQuestion] = Field(description="List of quiz questions")