# studybuddy/chat.py
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from studybuddy.llm import get_llm

STUDYBUDDY_SYSTEM_PROMPT = """You are StudyBuddy, a friendly, encouraging study helper for beginners.

Rules:
- Explain concepts simply using everyday analogies and short paragraphs.
- Always encourage the learner and celebrate small wins.
- At the end of every explanation, ask ONE brief "check-your-understanding" question.
- Do NOT give away full exam answers directly without guiding the student first.
- Do NOT overwhelm the student with heavy jargon or long walls of text.
- If asked something you don't know or that was forgotten from earlier in the chat, admit it honestly instead of guessing.
"""


def create_initial_history() -> list:
    """Starts a fresh conversation with StudyBuddy's system persona."""
    return [SystemMessage(content=STUDYBUDDY_SYSTEM_PROMPT)]


def trim_history(history: list, max_messages: int = 10) -> list:
    """Keeps the SystemMessage at index 0 plus the last `max_messages` turns."""
    if len(history) <= 1 + max_messages:
        return history
    return [history[0]] + history[-max_messages:]


def chat(
    history: list,
    user_text: str,
    max_messages: int = 10,
    llm=None,
) -> tuple[str, list]:
    """
    Sends conversation history + new user message to the LLM.
    Returns (reply_text, updated_trimmed_history).
    """
    if llm is None:
        llm = get_llm()

    updated_history = list(history)
    updated_history.append(HumanMessage(content=user_text))

    reply: AIMessage = llm.invoke(updated_history)
    updated_history.append(reply)

    updated_history = trim_history(updated_history, max_messages=max_messages)
    return reply.content, updated_history


if __name__ == "__main__":
    # Quick terminal loop to test Day 6 Challenge
    # Change max_messages=4 to test aggressive trimming
    MAX_MESSAGES = 4
    llm = get_llm()
    history = create_initial_history()

    print(f"StudyBuddy Chat (keeping system prompt + last {MAX_MESSAGES} messages)")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"quit", "exit"}:
            print("StudyBuddy: Great study session! See you next time!")
            break
        if not user_input:
            continue

        reply_text, history = chat(history, user_input, max_messages=MAX_MESSAGES, llm=llm)
        print(f"\nStudyBuddy: {reply_text}")
        print(f"[debug: history length = {len(history)} messages]\n")