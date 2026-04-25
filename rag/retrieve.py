from sentence_transformers import SentenceTransformer
import chromadb

_model = SentenceTransformer("all-MiniLM-L6-v2")
_client = chromadb.PersistentClient(path="./chroma_db")
_collection = _client.get_collection("markdown_docs")

def retrieve(query: str, n_results: int = 10) -> list[dict]:
    query_embedding = _model.encode(query).tolist()
    results = _collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    chunks = []
    for i, doc in enumerate(results["documents"][0]):
        chunks.append({
            "content": doc,
            "source": results["metadatas"][0][i].get("source", "unknown"),
            "distance": results["distances"][0][i]
        })
    return chunks