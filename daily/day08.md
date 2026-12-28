# Day 8: Load Your Documents and Summarise Them

## Document Counts & Metadata
- **PDF** (`data\01SCHOOL20042018.pdf`): **12 documents** (1 per page)  
  Sample metadata: `{'producer': 'Adobe PDF Library 15.0', 'creator': 'Adobe InDesign CC 2015 (Windows)', 'creationdate': '2018-04-16T21:21:43+05:30', 'moddate': '2018-04-16T21:21:48+05:30', 'trapped': '/False', 'source': 'data\\01SCHOOL20042018.pdf', 'total_pages': 12, 'page': 0, 'page_label': '1'}`
- **TXT / MD**: **0 documents** (no `.txt` or `.md` file in `data/` during this run)
- **Web** (`https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3&ssid=15&smid=10`): **1 document**  
  Sample metadata: `{'source': 'https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3&ssid=15&smid=10', 'title': 'SEBI | Public Issues', 'description': 'Securities and Exchange Board of India is made for protect the interests of investors in securities and to promote the development of, and to regulate the securities market and for matters connected therewith or incidental thereto', 'language': 'en'}`

## Stuff vs Map-Reduce Comparison
| Method | Document | Time Taken | LLM Calls | Completeness |
|---|---|---|---|---|
| **Stuff** | SEBI Public Issues web page (1 doc, truncated to 8,000 chars) | **1.99 s** | 1 | Good for short text; fast, single pass, though longer pages get cut off at the character cap. |
| **Map-Reduce** | `01SCHOOL20042018.pdf` (12 pages, batched in 3-page chunks) | **32.25 s** | 5 (4 map + 1 reduce) | More complete across the whole 12-page guide — captured budgeting, bank accounts (RD/FD), loans, investing, insurance, NPS, and regulators (RBI, SEBI, IRDAI, PFRDA). |

## Rate-Limit Fix & Key Learning
- Running all 12 pages in parallel with `.batch()` hit Groq's free-tier limit (`429 RateLimitError`: 10 RPM limit on `openai/gpt-oss-120b`).
- Grouping pages into 3-page chunks with a `6.5s` delay between calls reduced 13 concurrent calls down to 5 paced calls and completed cleanly in **32.25 s**.

## Takeaway
- **Faster:** Stuff (**1.99 s** vs **32.25 s** — roughly 16x faster because it makes 1 LLM call).
- **More complete:** Map-Reduce (processes every page before combining, so later pages are never dropped by context or character limits).

## Generated Summaries

### Web Page Summary (Stuff — 1.99 s)
- **What it is:** SEBI (Securities and Exchange Board of India) regulates public issues (IPOs, rights issues, REITs, etc.) and requires companies to file a DRHP/UDRHP preview prospectus before selling shares.
- **Where to find it:** SEBI's Public Issues portal lists 2,311 records filterable by date, company name, issue type, and filing status.
- **Key documents:** DRHP/UDRHP (initial draft), Addendum/Corrigendum (updates), and Final Offer Document (approved prospectus filed with ROC).
- **Beginner rules:** Read the prospectus, check issue size/price band, inspect lock-in and dilution, watch open/close/listing dates, and review risk factors.
- **Practical tip:** Filter by company or date range on SEBI → Filings → Public Issues → Draft Offer Documents, then skim Executive Summary, Financial Highlights, and Risk Factors.

### PDF Summary (Map-Reduce — 32.25 s)
- **Budget & Spend Wisely:** Track income, split expenses into needs and wants, and keep spending below income so leftover money can be saved or invested.
- **Bank Accounts & Easy Savings:** Covers Savings (minor operation from age 10), Current (business, no interest), RD (6–120 months), and FD (7 days–10 years).
- **When to Borrow & How:** Personal, vehicle, home, education (up to ₹10 lakh India / ₹20 lakh abroad, no collateral ≤ ₹4 lakh, 1-year grace, up to 15-year EMIs via Vidya Lakshmi), and agricultural loans.
- **Grow & Protect Your Money:** Stocks/mutual funds for growth, life and general insurance for protection, and NPS (ages 18–60, minimum ₹500/year) for retirement.
- **Who Keeps the System Safe:** RBI (banks & stability), SEBI (stock market), IRDAI (insurance), and PFRDA (pension funds).