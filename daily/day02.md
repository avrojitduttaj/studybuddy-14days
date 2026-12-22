# Day 02 — First LLM Call, System Prompts & Temperature

## What I Built

- Set up a Python virtual environment (`.venv`) and installed `langchain`, `langchain-groq`, and `python-dotenv`.
- Created `studybuddy/llm.py` with a reusable `get_llm()` helper.
- Added `.env.example`, `.gitignore`, and `requirements.txt` so API keys never leak to GitHub.

## Experiment 1: Same Question, Three System Messages

**Prompt:** "Explain what an LLM is in 3 short lines."

- **Patient Teacher:**  
  `An LLM (Large Language Model) is a computer program trained on huge amounts of text. It learns patterns in language so it can predict and generate words that make sense. You can talk to it like a chatbot, and it helps with writing, answering questions, and more.`
- **Strict Examiner:**  
  `LLM = Large Language Model: a neural network trained on massive text corpora to model language. It predicts the next token from context, enabling generation, completion, and comprehension of text. Built on the transformer architecture, it uses self‑attention to capture long‑range dependencies.`
- **Cricket Friend:**  
  `Think of an LLM as a massive batting line‑up, trained on every innings ever played – it “reads” the whole cricket archive. When you ask it a question, it picks the perfect shot (word) from its playbook, just like a seasoned batsman finding the right stroke. The result? A smooth, sometimes flamboyant, run‑chase of text that scores runs (answers) for you every time.`

## Experiment 2: Temperature 0 vs 1

- **At `temperature=0`:** Consistent, deterministic phrasing across runs.  
  `[Run 1] An LLM is like a batting maestro who’s studied every scorecard in history, so it can guess the next shot before the bowler even runs‑up.  Trained on billions of innings (data), it knows every field placement and can chase any query like a T20 chase.  Ask it a question and it plays a quick, run‑filled innings, delivering the answer faster than a Dhoni finish.`

`[Run 2] An LLM is like a batting maestro who’s studied every scorecard in the world, so it can guess the next shot before the bowler even runs‑up. Trained on billions of innings (text), it knows every field placement and can spin a response faster than a leg‑spin wizard in the IPL. Ask it a question and it plays a perfect cover‑drive of words, delivering the answer straight to the boundary.`

- **At `temperature=1`:** Noticeably more varied word choices and creative cricket references across runs.  
  `[Run 1] An LLM is like a batting all‑rounder who’s faced every type of bowler on the IPL circuit, soaking up all the runs (data) before stepping onto the field. It learns the perfect shot‑selection (language patterns) by watching endless innings, so it can chase any target (prompt) you set.  When you ask it a question, it swings the bat with a flick of its wrist, delivering a “boundary” of words in a single, confident stroke.`

  `[Run 2] Think of an LLM as a superstar batsman who’s read every innings ever played – it “knows” the game by memorising billions of runs (data). When you ask it a question, it steps onto the pitch and picks the perfect shot (word) from its massive playbook, just like a seasoned slogger. The crowd (you) cheers when it hits a six of perfect prose, but sometimes it goes for a risky scoop and ends up a duck‑out of context!`

## Key Takeaway

System messages steer *tone and role*, while `temperature` controls *predictability vs. creativity*—low temperature is ideal for factual study Q&A, higher temperature is better for brainstorming.
