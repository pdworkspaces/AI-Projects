import os
import chromadb
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader

DATA_PATH = "data"
CHROMA_PATH = "db"

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client(chromadb.config.Settings(persist_directory=CHROMA_PATH))
collection = client.get_or_create_collection(name="docs")


def load_documents():
    docs = []

    for file in os.listdir(DATA_PATH):
        path = os.path.join(DATA_PATH, file)

        if file.endswith(".pdf"):
            reader = PdfReader(path)
            for i, page in enumerate(reader.pages):
                docs.append((file, page.extract_text()))

        elif file.endswith(".txt"):
            with open(path, "r", encoding="utf-8") as f:
                docs.append((file, f.read()))

    return docs


def chunk_text(text, chunk_size=500):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]


def ingest():
    docs = load_documents()

    for doc_id, (file, text) in enumerate(docs):
        chunks = chunk_text(text)

        for chunk_id, chunk in enumerate(chunks):
            embedding = model.encode(chunk).tolist()

            collection.add(
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[{"source": file, "chunk": chunk_id}],
                ids=[f"{doc_id}-{chunk_id}"]
            )

    client.persist()
    print("✅ Ingestion complete with metadata")


if __name__ == "__main__":
    ingest()
