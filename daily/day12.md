# Day 12 (01/01/27) – Introduction to n8n

## What I Built
A 4-node visual workflow in n8n that fetches a Wikipedia summary via API, cleans the payload, and uses an LLM to turn it into 3 StudyBuddy bullet points:

`Manual Trigger` → `HTTP Request` → `Edit Fields (Set)` → `Basic LLM Chain` (+ Gemini/Groq Chat Model sub-node)

## Key Concepts in My Own Words
- **Triggers vs. Action Nodes:** Triggers are the starting point that kick off a workflow (e.g., clicking Manual Trigger, a Schedule, or an incoming Webhook). Action nodes do the actual work step-by-step after the trigger fires (fetching APIs, transforming text, calling an LLM).
- **JSON Items:** Every node in n8n communicates by passing an array of JSON objects (`items`) to the next node. Even a single API response is wrapped as an item inside that array so downstream nodes can process it uniformly.
- **Expressions (`{{ ... }}`):** Expressions let you dynamically pull data from earlier nodes or run small JavaScript/Luxon snippets—like `{{ $json.title }}` or `{{ $json.extract.slice(0, 800) }}`—without writing a full script.
- **Credentials:** API keys are stored separately inside n8n's encrypted credential manager and referenced by ID, keeping secrets completely out of the exported workflow JSON.
- **LangChain Mapping:** Root nodes (like `Basic LLM Chain`) handle the main workflow logic, while Sub-nodes (like the `Chat Model`) plug directly into them to supply the LLM, memory, or tools.

## Artifacts
- Workflow JSON: `n8n/day12-intro-workflow.json`
- Canvas screenshot captured showing green execution checks.