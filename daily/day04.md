# Day 4 — Prompt Templates & Your First Chain

**Date:** 24/12/2026  
**Challenge:** #14DaysOfAIAgents  

## What I Built
- Added `studybuddy/chains.py` with two LCEL chains:
  - `explain_chain`: takes `{level, topic}` and explains the concept in under 120 words.
  - `study_chain`: a two-step workflow that chains `explain_chain` directly into a revision-point extractor to output 3 bullet points.
- Moved all system prompts into `ChatPromptTemplate` definitions instead of hardcoding them in caller scripts.
- Ran `study_chain.batch()` across 3 Personal Finance Basics (India) topics in one shot.

## Workflow Diagram
```text
[ {level, topic} ]
        |
        v
[ EXPLAIN_TEMPLATE ] --> [ LLM ] --> [ StrOutputParser ]
                                             |
                                    (explanation text)
                                             |
                                             v
[ REVISION_POINTS_TEMPLATE ] <-- (lambda text: {"text": text})
        |
        v
[ LLM ] --> [ StrOutputParser ] --> [ 3 Revision Points ]