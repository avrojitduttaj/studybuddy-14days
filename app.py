from studybuddy.loaders import load_all
from studybuddy.chains import summarise_map_reduce

# Inside sidebar or main controls:
if st.button("Summarise my notes"):
    with st.spinner("Reading data/ and summarising..."):
        notes_docs = load_all("data")
        if not notes_docs:
            st.warning("No PDF or text files found in data/.")
        else:
            st.session_state["notes_summary"] = summarise_map_reduce(notes_docs)
            st.session_state["notes_count"] = len(notes_docs)

if "notes_summary" in st.session_state:
    st.subheader(f"Notes Summary ({st.session_state['notes_count']} documents loaded)")
    st.write(st.session_state["notes_summary"])