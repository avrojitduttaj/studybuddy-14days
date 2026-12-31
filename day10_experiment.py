import os
os.environ.setdefault("USER_AGENT", "studybuddy-14days/0.1")

from studybuddy.kb import build_index, get_retriever

store = build_index("data")

QUESTIONS = [
    "Why is starting a SIP early useful for compounding?",
    "How much money should someone keep in an emergency fund?",
    "What factors affect a CIBIL or credit score?",
    "What is the difference between saving and investing?",
    "How does SEBI protect retail investors in public issues?",
]

print("\n=== 1. Five Questions (k=3 similarity search) ===")
for i, q in enumerate(QUESTIONS, start=1):
    print(f"\nQ{i}: {q}")
    results = store.similarity_search(q, k=3)
    for rank, doc in enumerate(results, start=1):
        src = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "N/A")
        snippet = doc.page_content.replace("\n", " ")[:180]
        print(f"  [{rank}] {src} (page {page}) -> {snippet}...")

# Pick one question to compare k=2 vs k=6 and Similarity vs MMR
TEST_Q = "Why is starting a SIP early useful for compounding?"

print(f"\n=== 2. Comparing k=2 vs k=6 for: '{TEST_Q}' ===")
for k_val in (2, 6):
    docs = store.similarity_search(TEST_Q, k=k_val)
    print(f"\n--- k={k_val} ({len(docs)} results) ---")
    for rank, doc in enumerate(docs, start=1):
        src = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "N/A")
        print(f"  [{rank}] {src} (page {page}) -> {doc.page_content.replace(chr(10), ' ')[:110]}...")

print(f"\n=== 3. Similarity vs MMR (k=4) for: '{TEST_Q}' ===")
sim_retriever = get_retriever(k=4, search_type="similarity")
mmr_retriever = get_retriever(k=4, search_type="mmr", fetch_k=20)

print("\n--- Normal Similarity Search (k=4) ---")
for rank, doc in enumerate(sim_retriever.invoke(TEST_Q), start=1):
    print(f"  [{rank}] {doc.metadata.get('source')} (page {doc.metadata.get('page')}) -> {doc.page_content.replace(chr(10), ' ')[:110]}...")

print("\n--- MMR Diverse Search (k=4, fetch_k=20) ---")
for rank, doc in enumerate(mmr_retriever.invoke(TEST_Q), start=1):
    print(f"  [{rank}] {doc.metadata.get('source')} (page {doc.metadata.get('page')}) -> {doc.page_content.replace(chr(10), ' ')[:110]}...")