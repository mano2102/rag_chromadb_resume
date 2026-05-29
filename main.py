# main.py
from loaders.pdf_loader import load_pdf
from splitters.text_splitter import split_docs
from embeddings.gemini_embedding import embed_text
from vectorstore.chroma_store import add_documents, search
from llm.gemini_llm import ask_llm
from config.constants import PDF_PATH

def build_rag():

    # 1. Load PDF
    docs = load_pdf(PDF_PATH)

    # 2. Split into chunks
    chunks = split_docs(docs)

    # 3. Extract text
    texts = [doc.page_content for doc in chunks]

    # 4. Create embeddings
    embeddings = [embed_text(t) for t in texts]

    # 5. Store in Chroma
    add_documents(texts, embeddings)

    print("RAG system built successfully!")


def ask_question(question: str):

    # embed query
    query_embedding = embed_text(question)

    # retrieve relevant chunks
    results = search(question, query_embedding)

    docs = results["documents"][0]

    context = "\n".join(docs)

    # generate answer
    answer = ask_llm(context, question)

    print("\nANSWER:\n", answer)


if __name__ == "__main__":

    build_rag()

    while True:
        q = input("\nAsk question: ")
        ask_question(q)