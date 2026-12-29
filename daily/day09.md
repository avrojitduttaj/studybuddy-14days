# Day 9: Splitting Text & Local Embeddings

## What I Built
- Added `studybuddy/kb.py` with `split_docs(docs, chunk_size, chunk_overlap)` using `RecursiveCharacterTextSplitter` and `get_embeddings()` using Hugging Face `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions, running locally with zero API cost).
- Ran `day09_experiment.py` on **181 documents** loaded from `data/` (Indian personal finance PDFs and web docs).
- Updated `requirements.txt` with `langchain-text-splitters`, `langchain-huggingface`, `sentence-transformers`, and `numpy`.

## Chunk Size Experiment
| Chunk Size | Overlap | Total Chunks | Cuts Sentences? | Notes |
|------------|---------|--------------|-----------------|-------|
| 300        | 60      | 1710         | Yes             | Cut right after `"As"` mid-sentence. Too fragmented; breaks up definitions and context. |
| 1000       | 200     | 541          | No (clean page/section boundary in sample) | Balanced context and retrieval size; fits multiple chunks in a prompt cleanly. |
| 2000       | 400     | 302          | No (same clean end in sample) | Fewer chunks, but pulls in a lot of extra topics per chunk (e.g., borrowing + income vs expenses together). |

## Chosen Chunk Size & Reason
- **Chosen:** `chunk_size=1000`, `chunk_overlap=200`.
- **Why:** Splitting at 300 chars exploded 181 documents into 1,710 tiny chunks and cut sentences mid-thought (`"...As"`). At 2000 chars, chunks became too broad and mixed unrelated sections. **1000 chars with 200 overlap** keeps the index manageable (541 chunks) while preserving enough surrounding context for personal finance concepts.

## Embedding Similarity Experiment (`all-MiniLM-L6-v2`, 384-dim)
- **Finance sentences:**
  - `S1:SIP` — Starting a monthly SIP in a Nifty 50 index fund builds long-term wealth.
  - `S2:EmergFund` — Keep at least six months of living expenses in a liquid emergency fund.
  - `S3:CIBIL` — Paying your credit card bill in full before the due date protects your CIBIL score.
- **Unrelated sentences:**
  - `S4:Train` — The Virar to Churchgate AC local train is crowded during peak office hours.
  - `S5:Curry` — Adding fresh coriander leaves at the end improves the aroma of Bengali fish curry.
  - `S6:Workout` — Regular pull-ups and push-ups help build upper body strength at home.

### Cosine Similarity Matrix (6x6)
|              | S1:SIP | S2:EmergFund | S3:CIBIL | S4:Train | S5:Curry | S6:Workout |
|--------------|--------|--------------|----------|----------|----------|------------|
| S1:SIP       | 1.000  | 0.504        | 0.086    | 0.023    | -0.007   | 0.004      |
| S2:EmergFund | 0.504  | 1.000        | 0.141    | -0.076   | -0.057   | 0.067      |
| S3:CIBIL     | 0.086  | 0.141        | 1.000    | 0.001    | -0.004   | -0.047     |
| S4:Train     | 0.023  | -0.076       | 0.001    | 1.000    | 0.121    | 0.097      |
| S5:Curry     | -0.007 | -0.057       | -0.004   | 0.121    | 1.000    | 0.067      |
| S6:Workout   | 0.004  | 0.067        | -0.047   | 0.097    | 0.067    | 1.000      |

### Key Takeaways & Surprising Pair
- **Strongest match:** `S1:SIP <-> S2:EmergFund` (**0.504**) — clearly captures the shared "personal finance / savings / money" semantic space.
- **Surprising result:** `S4:Train <-> S5:Curry` (**0.121**) and `S4:Train <-> S6:Workout` (**0.097**) both scored *higher* than `S1:SIP <-> S3:CIBIL` (**0.086**). Because `all-MiniLM-L6-v2` is a general English model, India-specific terms like "SIP" and "CIBIL score" are far less connected in its embedding space than everyday finance vocabulary like "fund" and "expenses".
- **Takeaway for RAG:** Chunking + embeddings get you most of the way there, but domain-specific terms (like Indian finance acronyms) are a good reminder of why testing retrieval on real queries—and eventually hybrid search or query expansion—matters.

## Side Note
- `pypdf` printed a massive wall of font dictionary warnings (`fontTools is required to fully parse the encoding of a CFF Type1 font...`) when loading one of the PDFs, though text extraction still worked.