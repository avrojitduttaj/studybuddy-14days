from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.llm import get_llm

EXPLAIN_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy, a concise tutor. Explain the given topic to a "
            "{level} learner in under 120 words. Use simple Indian context where "
            "helpful (INR, UPI, SIPs, etc.) and skip fluff.",
        ),
        ("human", "Explain {topic}."),
    ]
)

REVISION_POINTS_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You extract exam-ready revision notes. Turn the provided explanation "
            "into exactly 3 short, crisp bullet points. No intro, no outro.",
        ),
        ("human", "{text}"),
    ]
)


def build_explain_chain(llm=None):
    """Single-step chain: {level, topic} -> explanation string."""
    model = llm or get_llm()
    return EXPLAIN_TEMPLATE | model | StrOutputParser()


def build_study_chain(llm=None):
    """Two-step workflow: {level, topic} -> explanation -> 3 revision points."""
    model = llm or get_llm()
    explain_step = build_explain_chain(model)
    return (
        explain_step
        | (lambda text: {"text": text})
        | REVISION_POINTS_TEMPLATE
        | model
        | StrOutputParser()
    )


# Module-level instances matching the Day 4 task names
explain_chain = build_explain_chain()
study_chain = build_study_chain()