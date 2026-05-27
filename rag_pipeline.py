from pdf_loader import load_pdf
from chunker import split_text
from embeddings import get_embeddings, embed_query
from vectorstore import VectorStore
from llm import generate_answer


def build_index(pdf_path):
    text = load_pdf(pdf_path)
    chunks = split_text(text)

    embeddings = get_embeddings(chunks)

    store = VectorStore(len(embeddings[0]))
    store.add(embeddings, chunks)

    return store


def ask_question(store, question):
    query_embedding = embed_query(question)

    relevant_chunks = store.search(query_embedding)

    context = "\n".join(relevant_chunks)

    return generate_answer(context, question)