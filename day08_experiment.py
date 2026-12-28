import os
import time
from pathlib import Path

os.environ.setdefault("USER_AGENT", "StudyBuddy/0.1")

from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from studybuddy.chains import summarise_stuff, summarise_map_reduce

data_dir = Path("data")
pdf_files = sorted(data_dir.glob("*.pdf"))
txt_files = sorted(list(data_dir.glob("*.md")) + list(data_dir.glob("*.txt")))

web_url = "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3&ssid=15&smid=10"

# 1. Load PDF, TXT/MD, and Web page
pdf_docs = PyPDFLoader(str(pdf_files[0])).load() if pdf_files else []
txt_docs = TextLoader(str(txt_files[0]), encoding="utf-8").load() if txt_files else []
web_docs = WebBaseLoader(web_url).load()

print(f"PDF docs: {len(pdf_docs)} | file: {pdf_files[0].name if pdf_files else 'None'} | sample metadata: {pdf_docs[0].metadata if pdf_docs else {}}")
print(f"TXT docs: {len(txt_docs)} | file: {txt_files[0].name if txt_files else 'None'} | sample metadata: {txt_docs[0].metadata if txt_docs else {}}")
print(f"WEB docs: {len(web_docs)} | sample metadata: {web_docs[0].metadata if web_docs else {}}")

# 2. Stuff summary on the web page
t0 = time.perf_counter()
web_summary = summarise_stuff(web_docs)
t1 = time.perf_counter()
print(f"\n--- WEB (Stuff) [{t1 - t0:.2f}s] ---\n{web_summary}")

# 3. Map-reduce summary on the PDF (or falls back to TXT if no PDF is in data/)
if pdf_docs:
    t2 = time.perf_counter()
    pdf_summary = summarise_map_reduce(pdf_docs)
    t3 = time.perf_counter()
    print(f"\n--- PDF (Map-Reduce) [{t3 - t2:.2f}s] ---\n{pdf_summary}")
elif txt_docs:
    print("\nNo PDF found in data/ — running Map-Reduce on TXT/MD file instead.")
    t2 = time.perf_counter()
    txt_summary = summarise_map_reduce(txt_docs)
    t3 = time.perf_counter()
    print(f"\n--- TXT/MD (Map-Reduce) [{t3 - t2:.2f}s] ---\n{txt_summary}")
else:
    print("\nNo PDF or TXT/MD files found in data/.")