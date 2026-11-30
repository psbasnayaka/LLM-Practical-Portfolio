import os
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

CHROMA_PATH = "./chroma_db"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"


def main():
    if not os.path.exists(CHROMA_PATH):
        print(f"Directory '{CHROMA_PATH}' does not exist! Please run ingest.py first.")
        return

    # Use CPU mode (num_gpu=0) for compatibility
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL, num_gpu=0)
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

    # 1. Check total chunks
    collection = db._collection
    count = collection.count()
    print("=" * 60)
    print(f"DATABASE SUMMARY")
    print(f"  Persist Directory : {os.path.abspath(CHROMA_PATH)}")
    print(f"  Collection Name   : {collection.name}")
    print(f"  Total Chunks      : {count}")
    print("=" * 60)

    if count == 0:
        print("Vector database is empty.")
        return

    # 2. Inspect a sample chunk from the database
    sample = collection.peek(limit=1)
    if sample and sample.get("documents"):
        print("\nSAMPLE CHUNK FROM DATABASE:")
        print(f"  ID       : {sample['ids'][0]}")
        print(f"  Metadata : {sample['metadatas'][0]}")
        print(f"  Content  : {sample['documents'][0][:200]}...")
        print("=" * 60)

    # 3. Test a similarity search query from Lab Sheet 5
    query = "what is computer science?"
    print(f"\nTEST SIMILARITY SEARCH")
    print(f"Query: '{query}'\n")

    results = db.similarity_search_with_score(query, k=2)
    for i, (doc, score) in enumerate(results, 1):
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Unknown")
        print(f"Result {i} (Distance score: {score:.4f}):")
        print(f"  Source : {os.path.basename(source)} (Page {page})")
        print(f"  Content:\n    {doc.page_content.strip()}")
        print("-" * 60)


if __name__ == "__main__":
    main()

