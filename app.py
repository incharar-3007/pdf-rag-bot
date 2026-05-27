import streamlit as st
from pdf_loader import load_pdf
from embedder import get_embedding
from vectorstore import VectorStore
from llm import generate_answer

st.title("📄 Ask My PDF Bot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    text = load_pdf(uploaded_file)

    chunks = text.split("\n")
    store = VectorStore()

    for chunk in chunks:
        if chunk.strip():
            emb = get_embedding(chunk)
            store.add(emb, chunk)

    st.success("PDF processed!")

    question = st.text_input("Ask a question")

    if question:
        q_emb = get_embedding(question)
        context = " ".join(store.search(q_emb))

        answer = generate_answer(context, question)

        st.write("### Answer:")
        st.write(answer)