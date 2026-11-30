import os
import sys
from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama, OllamaEmbeddings

CHROMA_PATH = "./chroma_db"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"
LLM_MODEL = "llama3.2:3b"

PROMPT_TEMPLATE = """You are a helpful and accurate University AI Assistant. Use the following retrieved university documents to answer the student's question.
If the answer cannot be found in the provided context, state that according to the provided documents the information is not explicitly stated, but provide any relevant information that is available.

Context:
{context}

Question: {question}

Answer:"""


def build_rag_chain():
    if not os.path.exists(CHROMA_PATH):
        print(f"Error: Vector store '{CHROMA_PATH}' not found. Please run 'python ingest.py' first.")
        sys.exit(1)

    # Initialize embeddings and ChromaDB retriever
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL, num_gpu=0)
    vector_store = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})

    # Initialize Ollama LLM (llama3.2:3b)
    llm = ChatOllama(model=LLM_MODEL, temperature=0.2, num_gpu=0)

    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "question": lambda x: x}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain, retriever


def main():
    print("\n" + "=" * 60)
    print("🎓 University AI Assistant (Terminal Chat Interface)")
    print("Loading RAG pipeline with ChromaDB and Ollama (Llama 3.2 3B)...")
    print("=" * 60)

    try:
        rag_chain, retriever = build_rag_chain()
        print("Ready! You can now ask questions about your documents.\n")
    except Exception as e:
        print(f"Error initializing pipeline: {e}")
        print("Please verify that Ollama is running ('ollama list').")
        sys.exit(1)

    while True:
        try:
            question = input("\nAsk a university question (or exit): ").strip()
            if not question:
                continue
            if question.lower() in ["exit", "quit", "q"]:
                print("Exiting University Assistant. Goodbye!")
                break

            print("\nSearching documents and generating answer...\n")
            response = rag_chain.invoke(question)
            print(f"Answer: {response}\n")

        except KeyboardInterrupt:
            print("\nExiting. Goodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()

