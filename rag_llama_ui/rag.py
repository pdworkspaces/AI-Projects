import chromadb
import requests
from sentence_transformers import SentenceTransformer

CHROMA_PATH = "db"

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client(chromadb.config.Settings(persist_directory=CHROMA_PATH))
collection = client.get_or_create_collection(name="docs")


def ask_llama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3:latest", "prompt": prompt, "stream": False},
    )
    return response.json()["response"]


def query_rag(question):
    query_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    docs = results["documents"][0]
    metas = results["metadatas"][0]

    context = ""
    citations = []

    for doc, meta in zip(docs, metas):
        context += doc + "\n"
        citations.append(f"{meta['source']} (chunk {meta['chunk']})")

    prompt = f"""
Answer using ONLY the context below.

Context:
{context}

Question:
{question}
"""

    answer = ask_llama(prompt)

    return answer, citations
