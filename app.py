import streamlit as st

from utils.pdf_reader import extract_text
from utils.embeddings import split_text
from utils.vector_store import create_vector_store
from utils.llm import ask_llm

st.set_page_config(page_title="Chat with PDF")

st.title("📄 Chat with PDF")

pdf = st.file_uploader("Upload PDF", type="pdf")

if pdf:

    with st.spinner("Reading PDF..."):

        text = extract_text(pdf)

        chunks = split_text(text)

        vector_store = create_vector_store(chunks)

    st.success("PDF processed successfully!")

    question = st.text_input("Ask a question")

    if question:

        docs = vector_store.similarity_search(question, k=3)

        context = "\n".join([doc.page_content for doc in docs])

        answer = ask_llm(context, question)

        st.write("### Answer")
        st.write(answer)