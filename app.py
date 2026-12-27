import streamlit as st
from dotenv import load_dotenv

# Loads GROQ_API_KEY from .env (keeps secrets out of app code)
load_dotenv()

from studybuddy.chat import chat, trim_history
from studybuddy.chains import study_chain, make_flashcards

st.set_page_config(
    page_title="StudyBuddy v0.1",
    layout="wide",
)

st.title("StudyBuddy v0.1")
st.caption("Your AI study companion for **Personal Finance Basics (India)**")

# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "sidebar_result" not in st.session_state:
    st.session_state.sidebar_result = None
if "sidebar_mode" not in st.session_state:
    st.session_state.sidebar_mode = None

# --- Sidebar: Explain & Flashcards ---
with st.sidebar:
    st.header("Study Modes")
    topic = st.text_input(
        "Topic to study",
        placeholder="e.g. SIP, Emergency Fund, CIBIL Score",
    )
    level = st.selectbox("Level", ["school", "college", "beginner"], index=1)

    col1, col2 = st.columns(2)
    explain_clicked = col1.button("Explain", use_container_width=True)
    flashcards_clicked = col2.button("Flashcards", use_container_width=True)

    st.divider()
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    # Run Explain (Day 4 study_chain)
    if explain_clicked:
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            with st.spinner(f"Explaining {topic}..."):
                try:
                    result = study_chain.invoke({"topic": topic, "level": level})
                    st.session_state.sidebar_mode = "explain"
                    st.session_state.sidebar_result = (topic, result)
                except Exception as e:
                    st.error(f"Could not run study_chain: {e}")

    # Run Flashcards (Day 5 make_flashcards)
    if flashcards_clicked:
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            with st.spinner(f"Creating flashcards for {topic}..."):
                try:
                    cards = make_flashcards(topic)
                    st.session_state.sidebar_mode = "flashcards"
                    st.session_state.sidebar_result = (topic, cards)
                except Exception as e:
                    st.error(f"Could not run make_flashcards: {e}")

    # Display Sidebar Output
    if st.session_state.sidebar_mode == "explain" and st.session_state.sidebar_result:
        res_topic, res_text = st.session_state.sidebar_result
        st.subheader(f"Explain: {res_topic}")
        st.markdown(res_text)

    elif st.session_state.sidebar_mode == "flashcards" and st.session_state.sidebar_result:
        res_topic, cards_obj = st.session_state.sidebar_result
        st.subheader(f"Flashcards: {res_topic}")
        # Handles Pydantic object with .cards list or plain list
        card_list = getattr(cards_obj, "cards", cards_obj)
        for i, card in enumerate(card_list, start=1):
            front = getattr(card, "question", None) or getattr(card, "front", f"Card {i}")
            back = getattr(card, "answer", None) or getattr(card, "back", str(card))
            with st.expander(f"Card {i}: {front}"):
                st.write(back)

# --- Main Chat Area (Day 6 History + Persona) ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask about SIPs, CIBIL score, tax saving, or emergency funds..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Trim history using your Day 6 helper before invoking
            trimmed_history = trim_history(st.session_state.messages)
            reply = chat(prompt, history=trimmed_history)
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})