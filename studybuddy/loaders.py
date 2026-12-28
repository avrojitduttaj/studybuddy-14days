from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from langchain_core.documents import Document


def load_all(folder: str = "data") -> list[Document]:
    """Load all PDF, TXT, and MD files from the given folder."""
    docs: list[Document] = []
    base = Path(folder)

    if not base.exists():
        return docs

    for path in sorted(base.iterdir()):
        if path.suffix.lower() == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() in {".txt", ".md"}:
            docs.extend(TextLoader(str(path), encoding="utf-8").load())

    return docs


def load_web(url: str) -> list[Document]:
    """Load a single public web page as LangChain Documents."""
    return WebBaseLoader(url).load()