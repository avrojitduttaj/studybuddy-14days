from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.loaders import load_all

CHROMA_DIR = "./chroma_db"
COLLECTION_NAME = "studybuddy"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


def split_docs(docs, chunk_size: int = 1000, chunk_overlap: int = 150):
    """Split documents into overlapping chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def get_embeddings():
    """Return the local HuggingFace embedding model."""
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def build_index(data_dir: str = "data", persist_directory: str = CHROMA_DIR) -> Chroma:
    """Create or load the persisted Chroma index, indexing only when empty."""
    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=persist_directory,
    )

    if not store.get(limit=1)["ids"]:
        docs = load_all(data_dir)
        chunks = split_docs(docs)
        store.add_documents(chunks)
        print(f"Indexed {len(chunks)} chunks from {len(docs)} documents into {persist_directory}")
    else:
        print(f"Loaded existing Chroma index from {persist_directory} (no re-embedding needed)")

    return store


def get_retriever(
    k: int = 4,
    search_type: str = "similarity",
    fetch_k: int = 20,
    persist_directory: str = CHROMA_DIR,
):
    """Return a LangChain retriever backed by the persisted Chroma store."""
    store = build_index(persist_directory=persist_directory)
    search_kwargs = {"k": k}
    if search_type == "mmr":
        search_kwargs["fetch_k"] = fetch_k

    return store.as_retriever(search_type=search_type, search_kwargs=search_kwargs)