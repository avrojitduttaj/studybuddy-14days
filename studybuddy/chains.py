
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Day 4: Topic explanation chain
study_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy, a friendly and accurate tutor. "
            "Explain concepts clearly using examples relevant to Indian students. "
            "Adapt your explanation to the student's requested level. "
            "Use headings and bullet points where helpful. "
            "For personal finance topics, explain risks and avoid promising returns.",
        ),
        (
            "human",
            "Explain the following topic: {topic}\n"
            "Student level: {level}\n\n"
            "Include a simple definition, key concepts, a practical example, "
            "common mistakes, and a short recap where relevant.",
        ),
    ]
)

study_chain = study_prompt | get_llm(temperature=0) | StrOutputParser()


# Day 5: Flashcard generation
def make_flashcards(topic: str, count: int = 5) -> FlashcardSet:
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are StudyBuddy, a concise tutor. Create beginner-friendly, "
                "accurate flashcards tailored to an Indian student context when relevant.",
            ),
            ("human", "Make {count} flashcards about: {topic}."),
        ]
    )
    structured_llm = get_llm(temperature=0).with_structured_output(FlashcardSet)
    chain = prompt | structured_llm
    return chain.invoke({"count": count, "topic": topic})


# Quiz generation
def make_quiz(topic: str, count: int = 3) -> QuizSet:
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are StudyBuddy, a strict examiner. Create clear multiple-choice "
                "questions with exactly 4 distinct options and a 0-based correct_index "
                "(0, 1, 2, or 3). Double-check that options[correct_index] is actually "
                "the right answer.",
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
