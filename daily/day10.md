# Day 10 — Vector Stores and Retrievers (`studybuddy-14days`)

## What I Built
- Updated `studybuddy/kb.py` with `build_index()` using `langchain-chroma` (`collection_name="studybuddy"`, `persist_directory="./chroma_db"`) and an empty-store guard (`if not store.get(limit=1)["ids"]:`) to prevent duplicate indexing across runs.
- Added `get_retriever()` supporting both `similarity` and `mmr` search types (`fetch_k=20`).
- Added `chroma_db/` to `.gitignore`.
- Ran `day10_experiment.py` twice:
  - **Run 1:** Indexed **527 chunks from 181 documents** into `./chroma_db`.
  - **Run 2:** Printed `Loaded existing Chroma index from ./chroma_db (no re-embedding needed)`.

## 5-Question Retrieval Check (`k=3`, Similarity Search)
| # | Question | Top Source & Page | Right Passage? | Notes |
|---|---|---|---|---|
| 1 | Why is starting a SIP early useful for compounding? | `Personal-Finance-for-School-Students.pdf` (page 74) | Yes | Directly explains that compound interest is reaped in the long run—the longer investments stay compounded, the greater the gain. |
| 2 | How much money should someone keep in an emergency fund? | `Personal-Finance-for-School-Students.pdf` (page 18) | Partial / No | Returned general budgeting and savings options (FD, mutual funds, shares) rather than a specific emergency-fund rule of thumb. |
| 3 | What factors affect a CIBIL or credit score? | `CH_01_KDH.pdf` (page 15) | Yes | Covers how poor vs. good credit ratings affect borrowing interest rates; `[3]` (page 22) also mentions credit-buying habits. |
| 4 | What is the difference between saving and investing? | `Personal-Finance-for-School-Students.pdf` (page 60) | Yes | `[1]` covers investing in shares/debentures; `[3]` (`CH_01_KDH.pdf`, page 16) explicitly contrasts low-risk savings plans vs. higher-risk, higher-return investments. |
| 5 | How does SEBI protect retail investors in public issues? | `01SCHOOL20042018.pdf` (page 9) | Yes | Directly introduces SEBI's role and establishment as the market regulator. |

**Score:** 4/5 right passages (meets the Day 10 target of at least 4).

## Key Observations
- **`k=2` vs `k=6` (for "Why is starting a SIP early useful for compounding?"):**
  - `k=2` stayed tight and focused (`Personal-Finance-for-School-Students.pdf`, pages 74 and 64).
  - `k=6` added useful context (`CH_01_KDH.pdf`, page 16) but also introduced drift—two adjacent chunks from the exact same page (page 16) and a less relevant savings-to-FD auto-sweep chunk (page 24).
- **Similarity vs MMR (`k=4`, `fetch_k=20`):**
  - **Normal similarity search** pulled 3 chunks from `Personal-Finance-for-School-Students.pdf` (pages 74, 64, 69) and 1 from `CH_01_KDH.pdf` (page 16).
  - **MMR** kept the best chunk (`page 74`) at rank 1, then diversified across sources and concepts—pulling `CH_01_KDH.pdf` future value tables (page 17) and financial habits (page 23), plus `Personal-Finance-for-School-Students.pdf` (page 27). Less overlap, though rank 3 (ATM-cum-debit cards) drifted slightly too far for diversity.
- **Minor housekeeping note:** `get_retriever()` currently calls `build_index()`, which reloads the embedding model each time it's invoked (seen in the extra `Loading weights` lines in section 3). Also, `pypdf` printed a harmless `fontTools is required` warning on `CH_01_KDH.pdf`—installing `fontTools` is optional if encoding issues show up.