# Day 1: What Is an AI Agent? (AI vs ML vs DL vs GenAI)

## Chatbot vs. AI Agent
A chatbot simply responds to a prompt with text. An AI agent uses an LLM to plan, use external tools, make decisions, and take multiple steps to complete a goal.

## The Four Circles (in my own words)
- **AI (Artificial Intelligence):** Broad umbrella of making machines act smart. (Examples: Chess bots, smart traffic lights)
- **ML (Machine Learning):** Teaching machines to learn from data without hardcoding every rule. (Examples: Spam filters, house price predictors)
- **DL (Deep Learning):** Neural networks with many layers that handle complex inputs like vision and voice. (Examples: Face unlock, voice assistants)
- **GenAI (Generative AI):** Deep learning that generates brand-new text, images, or code. (Examples: ChatGPT, Gemini)

*(The AI Agent sits on top of these circles as the layer that uses the LLM plus tools to act.)*

## Same Prompt Twice Test
- **Question asked:** Explain how an AI agent differs from a normal chatbot using a simple Indian daily-life analogy, in 3 short sentences.
- **Difference noted:** Both runs gave the same core distinction (reacting vs. planning and using tools) in 3 sentences, but swapped the analogies and phrasing completely—Run 1 compared a **railway enquiry counter staff vs. a travel agent**, while Run 2 compared a **local kirana shopkeeper vs. a household helper**. This happens because LLMs predict tokens probabilistically rather than returning a hardcoded answer.

## Hallucination Caught
- **Local/Recent Fact Tested:** What are the exact first and last AC local train timings leaving Virar towards Churchgate on Sundays, including the platform number?
- **What the chatbot claimed:** It hedged with ranges instead of exact timings—claiming the first train was around **5:50–5:57 AM** and the last train was around **9:16 PM (21:16)**, possibly going up to **10:44 PM (22:44)**—and couldn't give a fixed platform number.
- **Actual verified fact:** Per **m-Indicator**, the exact Sunday AC local timings from Virar towards Churchgate are **5:57 AM** (first) and **9:28 PM** (last). Even with web access, aggregators and LLM summaries often mix up weekday/weekend timetables and give outdated or inaccurate estimates.