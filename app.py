import streamlit as st
from studybuddy.rag import ask_notes

# Inside your mode selector / sidebar
mode = st.sidebar.radio("Mode", ["Chat", "Ask my notes"])

if mode == "Ask my notes":
    st.subheader("Ask my notes (RAG)")
    question = st.text_input("Ask a question grounded in your documents:")
    
    if st.button("Ask") and question:
        with st.spinner("Searching your notes..."):
            result = ask_notes(question)
        
        st.markdown("### Answer")
        st.write(result["answer"])
        
        with st.expander("View Sources"):
            for i, doc in enumerate(result["docs"], 1):
                src = doc.metadata.get("source", "unknown")
                page = doc.metadata.get("page", "-")
                st.markdown(f"**{i}. {src} (p.{page})**")
                st.caption(doc.page_content[:400] + "...")