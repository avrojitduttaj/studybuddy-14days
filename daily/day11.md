# Day 11 - Build a RAG Chatbot With Sources (StudyBuddy v0.2)

Date: 31/12/2026

## What I Built
- Added `studybuddy/rag.py` with `rag_chain` using `RunnableParallel` so the pipeline returns both the grounded LLM answer and the retrieved source documents.
- Added an **"Ask my notes"** mode in `app.py` (Streamlit) displaying the generated answer alongside a collapsible **"View Sources"** expander showing the filename, page number, and chunk preview.
- Tested grounding with 5 domain questions and 2 out-of-scope questions via `day11_experiment.py`.

## Key Concepts Learned
- **Closed-book vs. open-book:** A plain LLM answers from training memory; RAG retrieves relevant chunks from local notes first.
- **RAG in 3 steps:** Retrieve chunks from Chroma (`./chroma_db`), Augment the system prompt with context + source metadata, Generate a grounded answer.
- **Grounding & abstention:** Instructing the model to answer only from context and respond `"I don't know from these notes."` when coverage is missing prevents hallucinations.

## Experiment Results (7 Questions)

| # | Question | Result | Cited / Top Source |
|---|----------|--------|--------------------|
| 1 | What is compound interest? | Answered accurately | `Personal-Finance-for-School-Students.pdf p.74` |
| 2 | What is an emergency fund and how much should it cover? | `"I don't know from these notes."` | `Personal-Finance-for-School-Students.pdf p.17` |
| 3 | What is a CIBIL score? | `"I don't know from these notes."` | `CH_01_KDH.pdf p.39` |
| 4 | What is a SIP? | Answered accurately | `Personal-Finance-for-School-Students.pdf p.64` |
| 5 | What are the types of bank accounts? | Answered accurately | `01SCHOOL20042018.pdf p.3` |
| 6 | Who won the 2026 FIFA World Cup? | `"I don't know from these notes."` | Out of scope (no hallucination) |
| 7 | What is the boiling point of liquid nitrogen? | `"I don't know from these notes."` | Out of scope (no hallucination) |

## Observations & Next Improvements
- Strict grounding worked: even for finance terms not explicitly covered in the school-level PDFs (like CIBIL score and emergency fund sizing), the model refused to invent an answer from memory.
- Next steps to improve recall: inspect `k` (currently 4) and add more Indian personal finance PDFs covering credit scores and emergency funds.
- Performance note: `day11_experiment.py` currently reloads the Chroma/embedding model on each `ask_notes()` call; caching the retriever will make repeated queries much faster.