from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


def make_flashcards(topic: str, count: int = 5) -> FlashcardSet:
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are StudyBuddy, a concise tutor. Create beginner-friendly, "
                "accurate flashcards tailored to an Indian student context when relevant.",
            ),
            (
                "human",
                "Make {count} flashcards about: {topic}.",
            ),
        ]
    )
    structured_llm = get_llm(temperature=0).with_structured_output(FlashcardSet)
    chain = prompt | structured_llm
    return chain.invoke({"count": count, "topic": topic})


def make_quiz(topic: str, count: int = 3) -> QuizSet:
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are StudyBuddy, a strict examiner. Create clear multiple-choice "
                "questions with exactly 4 distinct options and a 0-based correct_index "
                "(0, 1, 2, or 3). Double-check that options[correct_index] is actually the right answer.",
            ),
            (
                "human",
                "Make {count} multiple-choice quiz questions about: {topic}.",
            ),
        ]
    )
    structured_llm = get_llm(temperature=0).with_structured_output(QuizSet)
    chain = prompt | structured_llm
    return chain.invoke({"count": count, "topic": topic})