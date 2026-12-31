from studybuddy.rag import ask_notes

questions = [
    # 5 answerable questions (adjust based on your actual PDFs in data/)
    "What is compound interest?",
    "What is an emergency fund and how much should it cover?",
    "What is a CIBIL score?",
    "What is a SIP?",
    "What are the types of bank accounts?",
    # 2 unanswerable questions
    "Who won the 2026 FIFA World Cup?",
    "What is the boiling point of liquid nitrogen?",
]

for i, q in enumerate(questions, 1):
    print(f"\n--- Q{i}: {q} ---")
    res = ask_notes(q)
    print(res["answer"])
    sources = [f"{d.metadata.get('source', 'unknown')} p.{d.metadata.get('page', '-')}" for d in res["docs"]]
    print("Retrieved:", sources)