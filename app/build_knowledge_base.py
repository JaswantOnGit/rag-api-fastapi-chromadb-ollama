"""
build_knowledge_base.py

Loads a profile document, splits it into chunks, converts each chunk into a
vector embedding using Ollama (nomic-embed-text), and stores the chunks in a
local ChromaDB collection so they can be retrieved by semantic search later.

Run this once (or whenever profile.txt changes) before starting the API:
    python build_knowledge_base.py
"""

import chromadb
import ollama

EMBED_MODEL = "nomic-embed-text"
CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "personal_profile"
SOURCE_FILE = "profile.txt"


def load_and_chunk(path: str) -> list[str]:
    """Split the source document into simple line-based chunks."""
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    return lines


def build_knowledge_base():
    chunks = load_and_chunk(SOURCE_FILE)
    print(f"Loaded {len(chunks)} chunks from {SOURCE_FILE}")

    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_or_create_collection(COLLECTION_NAME)

    for i, chunk in enumerate(chunks):
        embedding = ollama.embeddings(model=EMBED_MODEL, prompt=chunk)["embedding"]
        collection.add(
            ids=[f"chunk_{i}"],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[{"source": SOURCE_FILE}],
        )

    print(f"Added {len(chunks)} chunks to the '{COLLECTION_NAME}' collection.")
    print("Knowledge base built successfully!")


if __name__ == "__main__":
    build_knowledge_base()
