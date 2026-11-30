import os
import sys
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

DATA_DIR = "./data"
CHROMA_PATH = "./chroma_db"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"


def ingest():
    if not os.path.exists(DATA_DIR):
        print(f"Directory '{DATA_DIR}' does not exist. Creating it...")
        os.makedirs(DATA_DIR, exist_ok=True)
        print(f"Please place your PDF files into '{DATA_DIR}' and re-run.")
        return

    # Find PDF files in data folder (ignoring lab sheet instructions if placed there)
    pdf_files = [
        f for f in os.listdir(DATA_DIR)
        if f.lower().endswith(".pdf") and not f.lower().startswith("lab sheet")
    ]

    if not pdf_files:
        # Fallback to any PDF in data/ if no other document is present
        all_pdfs = [f for f in os.listdir(DATA_DIR) if f.lower().endswith(".pdf")]
        if all_pdfs:
            pdf_files = all_pdfs
        else:
            print(f"No PDF files found in {DATA_DIR}.")
            return

    print(f"Found {len(pdf_files)} PDF document(s) in '{DATA_DIR}':")
    for f in pdf_files:
        print(f" - {f}")

    # 1. Load documents
    documents = []
    for file in pdf_files:
        pdf_path = os.path.join(DATA_DIR, file)
        print(f"\nLoading: {file}...")
        try:
            loader = PyMuPDFLoader(pdf_path)
            loaded_docs = loader.load()
            print(f"  Loaded {len(loaded_docs)} page(s).")
            documents.extend(loaded_docs)
        except Exception as e:
            print(f"  Error loading {file}: {e}")

    if not documents:
        print("No documents loaded. Exiting.")
        return

    print(f"\nTotal pages loaded: {len(documents)}")

    # 2. Split text into chunks
    print("\nSplitting text into chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100,
        add_start_index=True
    )
    chunks = splitter.split_documents(documents)
    print(f"Generated {len(chunks)} text chunk(s).")

    # 3. Generate embeddings and persist to ChromaDB
    print(f"\nGenerating embeddings using Ollama model: '{EMBEDDING_MODEL}'...")
    print(f"Target ChromaDB directory: '{CHROMA_PATH}'")

    try:
        embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=CHROMA_PATH
        )
        print("\nDocument ingestion completed successfully!")
        print(f"Vector store persisted to: {os.path.abspath(CHROMA_PATH)}")
    except Exception as e:
        err_msg = str(e).lower()
        if "cuda" in err_msg or "ptx" in err_msg or "overrun" in err_msg or "500" in err_msg:
            print(f"\nGPU/CUDA driver incompatibility detected: {e}")
            print("Retrying embedding generation on CPU (num_gpu=0)...")
            try:
                embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL, num_gpu=0)
                vector_store = Chroma.from_documents(
                    documents=chunks,
                    embedding=embeddings,
                    persist_directory=CHROMA_PATH
                )
                print("\nDocument ingestion completed successfully in CPU mode!")
                print(f"Vector store persisted to: {os.path.abspath(CHROMA_PATH)}")
                return
            except Exception as cpu_err:
                print(f"\nError running in CPU mode: {cpu_err}")

        print(f"\nError during embedding or vector storage: {e}")
        print("\nTroubleshooting tips:")
        print("1. Ensure Ollama service is running (test in browser: http://localhost:11434).")
        print(f"2. Ensure the embedding model is downloaded: 'ollama pull {EMBEDDING_MODEL}'")
        sys.exit(1)


if __name__ == "__main__":
    ingest()
