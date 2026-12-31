from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are StudyBuddy, a helpful study assistant. "
     "Answer ONLY using the provided context below. "
     "If the answer is not in the context, reply exactly: \"I don't know from these notes.\" "
     "Do not use outside knowledge or guess. "
     "Cite the source filename and page number in brackets at the end of each fact, e.g., [notes.pdf p.3].\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])

def format_docs(docs):
    return "\n\n".join(
        f"[{d.metadata.get('source', 'unknown')} p.{d.metadata.get('page', '-')}]\n{d.page_content}"
        for d in docs
    )

def get_rag_chain(k: int = 4):
    """Returns a chain that outputs both the LLM answer and the source documents."""
    retriever = get_retriever(k=k)
    
    answer_chain = (
        RunnablePassthrough.assign(context=lambda x: format_docs(x["docs"]))
        | rag_prompt
        | get_llm()
        | StrOutputParser()
    )
    
    return (
        RunnableParallel(docs=retriever, question=RunnablePassthrough())
        .assign(answer=answer_chain)
    )

def ask_notes(question: str, k: int = 4) -> dict:
    """Convenience function returning {'answer': str, 'docs': list[Document]}."""
    chain = get_rag_chain(k=k)
    return chain.invoke(question)

if __name__ == "__main__":
    result = ask_notes("What is a transformer?")
    print("ANSWER:\n", result["answer"])
    print("\nSOURCES:")
    for d in result["docs"]:
        print(f"- {d.metadata.get('source')} (p.{d.metadata.get('page', '-')})")