import chromadb
from config.constants import RAG_COLLECTION

chroma_client=chromadb.Client()
collection=chroma_client.get_or_create_collection(name=RAG_COLLECTION)


def add_documents(docs,embeddings):
    collection.add(
        ids=[f"id{i}" for i in range(len(docs))],
        documents=docs,
        embeddings=embeddings
    )


def search(query,query_embedding,top_k=3):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

