"""
main.py

FastAPI application exposing a local Retrieval-Augmented Generation (RAG) API.

Endpoints
---------
GET  /ask         Answer a question using semantic search over stored profile
                   chunks, optionally scoped to a single user via ?user=
POST /documents    Store a new user's profile text in the vector store, split
                    into chunks and embedded, tagged with that user's ID

The pipeline behind /ask is the standard three-step RAG loop:
    1. Retrieve  -> ChromaDB semantic search for the most relevant chunks
    2. Augment   -> add those chunks to the prompt as context
    3. Generate  -> Ollama (qwen2.5:0.5b) produces the final answer
"""

from fastapi import FastAPI, Query
from pydantic import BaseModel
import chromadb
import ollama

EMBED_MODEL = "nomic-embed-text"
GEN_MODEL = "qwen2.5:0.5b"
CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "personal_profile"
N_RESULTS = 3

app = FastAPI(title="RAG API", description="A local RAG API built with FastAPI, ChromaDB, and Ollama.")

client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(COLLECTION_NAME)


class DocumentIn(BaseModel):
    user_name: str
    content: str


def embed(text: str) -> list[float]:
    return ollama.embeddings(model=EMBED_MODEL, prompt=text)["embedding"]


def retrieve_context(question: str, user: str | None = None, n_results: int = N_RESULTS) -> list[str]:
    query_embedding = embed(question)
    where = {"user_name": user} if user else None
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where=where,
    )
    return results["documents"][0] if results["documents"] else []


def generate_answer(question: str, context_chunks: list[str]) -> str:
    context_text = "\n".join(context_chunks)
    prompt = (
        f"Use the following context to answer the question. "
        f"If the answer isn't in the context, say you don't know.\n\n"
        f"Context:\n{context_text}\n\nQuestion: {question}\nAnswer:"
    )
    response = ollama.chat(
        model=GEN_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"].strip()


@app.get("/ask")
def ask(
    question: str = Query(..., description="The question to answer"),
    user: str | None = Query(None, description="Optional user_name to scope retrieval to one person"),
):
    context_chunks = retrieve_context(question, user=user)
    answer = generate_answer(question, context_chunks)
    response = {
        "question": question,
        "answer": answer,
        "context_used": context_chunks,
    }
    if user:
        response["filtered_by_user"] = user
    return response


@app.post("/documents")
def add_document(doc: DocumentIn):
    chunks = [line.strip() for line in doc.content.split("\n") if line.strip()]
    for i, chunk in enumerate(chunks):
        embedding = embed(chunk)
        collection.add(
            ids=[f"{doc.user_name}_chunk_{i}"],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[{"user_name": doc.user_name}],
        )
    return {
        "message": f"Added {len(chunks)} chunks for user '{doc.user_name}'.",
        "user_name": doc.user_name,
        "chunks_added": len(chunks),
    }
