import time
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.llm import get_llm

_summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following Indian personal finance material for a beginner in 5 clear bullet points. "
    "Use simple language and keep key numbers/rules accurate:\n\n{text}"
)

summarise_chain = _summarise_prompt | get_llm() | StrOutputParser()


def summarise_stuff(docs: list[Document], max_chars: int = 8000) -> str:
    """Stuff method: put text into one single prompt (fast, for short docs)."""
    combined = "\n\n".join(d.page_content for d in docs)[:max_chars]
    return summarise_chain.invoke({"text": combined})


def summarise_map_reduce(docs: list[Document], batch_size: int = 3, delay_s: float = 6.5) -> str:
    """Map-reduce method: summarise in small paced batches to stay under Groq RPM limits."""
    non_empty = [d for d in docs if d.page_content.strip()]
    if not non_empty:
        return "No documents found to summarise."

    # Group pages into ~3-page chunks so a 12-page PDF only takes 4 map calls instead of 12
    chunks = []
    for i in range(0, len(non_empty), batch_size):
        chunk_text = "\n\n".join(d.page_content for d in non_empty[i : i + batch_size])
        chunks.append(chunk_text[:6000])

    page_summaries = []
    for idx, chunk in enumerate(chunks):
        if idx > 0 and delay_s > 0:
            time.sleep(delay_s)
        page_summaries.append(summarise_chain.invoke({"text": chunk}))

    if len(page_summaries) == 1:
        return page_summaries[0]

    # Reduce step
    time.sleep(delay_s)
    merged = "\n\n".join(page_summaries)
    return summarise_chain.invoke({"text": merged})