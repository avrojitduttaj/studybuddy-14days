## StudyBuddy v0.1 (Web App)

A Streamlit web app bringing together Days 2–6 of `#14DaysOfAIAgents`, focused on **Personal Finance Basics (India)**.

![StudyBuddy v0.1 Screenshot](assets/studybuddy-v0.1.png)

### Features
- **Chat Mode:** Multi-turn conversation with history trimming (`st.session_state` + Day 6 persona).
- **Explain Mode:** Two-step LCEL `study_chain` for structured topic explanations (Day 4).
- **Flashcards Mode:** Pydantic-validated flashcards displayed in interactive expanders (Day 5).

### Run Locally
```bash
pip install -r requirements.txt
# Add GROQ_API_KEY=... to your .env file
streamlit run app.py