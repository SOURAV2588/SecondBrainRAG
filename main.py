import os

from dotenv import load_dotenv
load_dotenv()

import chromadb
from rag.ingest import ingest
from rag.answer import answer

def needs_ingestion() -> bool:
    try:
        client = chromadb.PersistentClient(path="./chroma_db")
        collection = client.get_collection("markdown_docs")
        return collection.count() == 0
    except:
        return True  # collection doesn't exist yet

def main():
    if needs_ingestion():
        print("No existing index found. Ingesting documents...")
        docs_path = os.path.join(os.path.dirname(__file__), "./docs")
        ingest(docs_path)
    else:
        print("Existing index found. Skipping ingestion.")

    print("Markdown RAG — type 'quit' to exit\n")
    while True:
        query = input("You: ").strip()
        if query.lower() == "quit":
            break
        if not query:
            continue
        # response = answer(query)
        # print(f"\nAssistant: {response}\n")
        answer(query)

if __name__ == "__main__":
    main()