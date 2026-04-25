import glob
import os

import chromadb
import frontmatter
from sentence_transformers import SentenceTransformer


def load_markdown_files(docs_dir: str) -> list[dict]:
    documents = []
    print(f"Looking for files in: {os.path.abspath(docs_dir)}")
    for filepath in glob.glob(f"{docs_dir}/**/*.md", recursive=True):
        with open(filepath, "r") as f:
            post = frontmatter.load(f)
            documents.append({
                "content": post.content,
                "metadata": {"source": filepath, **post.metadata}
            })
    return documents


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap  # overlap prevents cutting context at boundaries
    return chunks


def ingest(docs_dir: str = "docs"):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    client = chromadb.PersistentClient(path="./chroma_db")

    # Delete and recreate collection for clean ingestion
    try:
        client.delete_collection("markdown_docs")
    except:
        pass
    collection = client.create_collection("markdown_docs")

    documents = load_markdown_files(docs_dir)
    print(f"Loaded {len(documents)} markdown files")

    all_chunks, all_ids, all_embeddings, all_metadata = [], [], [], []

    for doc in documents:
        chunks = chunk_text(doc["content"])
        for i, chunk in enumerate(chunks):
            chunk_id = f"{doc['metadata']['source']}::chunk_{i}"
            embedding = model.encode(chunk).tolist()
            all_chunks.append(chunk)
            all_ids.append(chunk_id)
            all_embeddings.append(embedding)
            all_metadata.append(doc["metadata"])

    collection.add(
        documents=all_chunks,
        embeddings=all_embeddings,
        ids=all_ids,
        metadatas=all_metadata
    )
    print(f"Ingested {len(all_chunks)} chunks into ChromaDB")


if __name__ == "__main__":
    docs_path = os.path.join(os.path.dirname(__file__), "../docs")
    ingest(docs_path)