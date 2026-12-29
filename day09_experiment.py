import numpy as np
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings


def cosine(x, y):
    return float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y)))


def test_chunk_sizes(docs):
    configs = [
        (300, 60),
        (1000, 200),
        (2000, 400),
    ]
    print("=== CHUNK SIZE EXPERIMENT ===")
    for size, overlap in configs:
        chunks = split_docs(docs, chunk_size=size, chunk_overlap=overlap)
        print(f"\nChunk size: {size} | Overlap: {overlap} | Total chunks: {len(chunks)}")
        if len(chunks) > 1:
            sample = chunks[1].page_content.strip().replace("\n", " ")
            print(f"Sample chunk[1] start: {sample[:120]!r}")
            print(f"Sample chunk[1] end:   {sample[-120:]!r}")


def test_embeddings():
    sentences = [
        "Starting a monthly SIP in a Nifty 50 index fund builds long-term wealth.",
        "Keep at least six months of living expenses in a liquid emergency fund.",
        "Paying your credit card bill in full before the due date protects your CIBIL score.",
        "The Virar to Churchgate AC local train is crowded during peak office hours.",
        "Adding fresh coriander leaves at the end improves the aroma of Bengali fish curry.",
        "Regular pull-ups and push-ups help build upper body strength at home.",
    ]
    short_labels = ["S1:SIP", "S2:EmergFund", "S3:CIBIL", "S4:Train", "S5:Curry", "S6:Workout"]

    print("\n=== LOADING LOCAL EMBEDDINGS MODEL ===")
    emb = get_embeddings()
    vectors = emb.embed_documents(sentences)
    print(f"Embedding dimension: {len(vectors[0])}")

    print("\n=== COSINE SIMILARITY MATRIX (6x6) ===")
    header = "              " + " ".join(f"{lbl:>12}" for lbl in short_labels)
    print(header)
    for i, row_label in enumerate(short_labels):
        scores = [cosine(vectors[i], vectors[j]) for j in range(len(sentences))]
        row = f"{row_label:<13} " + " ".join(f"{s:12.3f}" for s in scores)
        print(row)

    print("\n=== PAIRWISE SCORES (SORTED HIGH TO LOW) ===")
    pairs = []
    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences)):
            pairs.append((cosine(vectors[i], vectors[j]), short_labels[i], short_labels[j]))
    for score, a, b in sorted(pairs, reverse=True):
        print(f"{score:.3f}  |  {a}  <->  {b}")


if __name__ == "__main__":
    docs = load_all("data")
    print(f"Loaded {len(docs)} documents from data/")
    test_chunk_sizes(docs)
    test_embeddings()