# Day 6 (26/12/26) – A Chatbot That Remembers

## What I Learned
- LLMs are stateless: every API call starts from scratch with no memory of past turns.
- Chatbots simulate memory by storing messages in a list and sending the full list on every turn.
- Longer history increases token usage, cost, and latency, and can hit the context window limit.
- Trimming keeps the `SystemMessage` (persona) at index 0 plus only the last `N` messages.

## Challenge Results: Before vs. After Trimming

### Before Trimming (Full History)
- **Turn 1:** Shared my name and exam date.
- **Turns 2–3:** Asked unrelated study questions.
- **Turn 4:** Asked what StudyBuddy remembers.
- **Result:** It accurately recalled both my name and exam date.

### After Trimming (`SystemMessage` + last 4 messages)
- **Turn 1:** Shared my name and exam date.
- **Turn 2:** Asked an unrelated question (history had `[System, H1, A1, H2, A2]`).
- **Turn 3:** Asked a second unrelated question (`H1` and `A1` got trimmed out!).
- **Turn 4:** Asked for my name and exam date.
- **Result:** StudyBuddy forgot both because Turn 1 had already been dropped from the list.

## What I Built
- Added `studybuddy/chat.py` with:
  - StudyBuddy's persona in `STUDYBUDDY_SYSTEM_PROMPT` (encouraging, asks a check-your-understanding question after explanations).
  - `chat(history, user_text, max_messages=10)` returning `(reply_text, updated_history)`.
  - `trim_history()` keeping the system message plus the last `N` messages.