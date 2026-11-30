import os
import streamlit as st
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_DIR = "./data"
CHROMA_PATH = "./chroma_db"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"
LLM_MODEL = "llama3.2:3b"

st.set_page_config(page_title="University AI Assistant", page_icon="🎓", layout="wide")

PROMPT_TEMPLATE = """You are a helpful and accurate University AI Assistant. Use the following retrieved university documents to answer the student's question.
If the answer cannot be found in the provided context, state that according to the provided documents the information is not explicitly stated, but provide any relevant information that is available.

Context:
{context}

Question: {question}

Answer:"""


@st.cache_resource
def get_vector_store():
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL, num_gpu=0)
    return Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)


@st.cache_resource
def get_llm():
    return ChatOllama(model=LLM_MODEL, temperature=0.2, num_gpu=0)


def format_docs(docs):
    return "\n\n".join(
        f"[Source: {os.path.basename(doc.metadata.get('source', 'Unknown'))} (Page {doc.metadata.get('page', '?')})]\n{doc.page_content}"
        for doc in docs
    )


# Sidebar controls
with st.sidebar:
    st.title("📚 Knowledge Base")
    vector_store = get_vector_store()
    chunk_count = vector_store._collection.count()
    st.metric(label="Total Chunks in DB", value=chunk_count)

    st.markdown("---")
    st.subheader("Upload University PDF")
    uploaded_file = st.file_uploader("Upload additional PDF", type=["pdf"])

    if uploaded_file is not None:
        if st.button("Process & Ingest PDF"):
            with st.spinner(f"Ingesting '{uploaded_file.name}'..."):
                os.makedirs(DATA_DIR, exist_ok=True)
                save_path = os.path.join(DATA_DIR, uploaded_file.name)
                with open(save_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                # Load & split
                loader = PyMuPDFLoader(save_path)
                docs = loader.load()
                splitter = RecursiveCharacterTextSplitter(
                    chunk_size=600,
                    chunk_overlap=100,
                    add_start_index=True,
                )
                new_chunks = splitter.split_documents(docs)

                # Add to ChromaDB
                vector_store.add_documents(new_chunks)
                st.success(f"Added {len(new_chunks)} chunks from {uploaded_file.name}!")
                st.rerun()

    st.markdown("---")
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()


# Main Chat Interface
st.title("🎓 University AI Assistant")
st.caption("Ask questions based on university documents")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display prior chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "sources" in msg and msg["sources"]:
            with st.expander("🔍 View Retrieved Sources"):
                for src in msg["sources"]:
                    st.markdown(f"**{src['file']} (Page {src['page']})**")
                    st.caption(src["snippet"])

# User Input
if prompt := st.chat_input("Ask your university question..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant answer
    with st.chat_message("assistant"):
        with st.spinner("Searching documents & thinking..."):
            retriever = vector_store.as_retriever(search_kwargs={"k": 4})
            retrieved_docs = retriever.invoke(prompt)

            llm = get_llm()
            rag_prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
            rag_chain = rag_prompt | llm | StrOutputParser()

            context_str = format_docs(retrieved_docs)
            response = rag_chain.invoke({"context": context_str, "question": prompt})

            st.markdown(response)

            sources_info = []
            for doc in retrieved_docs:
                file_name = os.path.basename(doc.metadata.get("source", "Unknown"))
                page_num = doc.metadata.get("page", "?")
                snippet = doc.page_content.strip()[:250] + "..."
                sources_info.append({"file": file_name, "page": page_num, "snippet": snippet})

            with st.expander("🔍 View Retrieved Sources"):
                for src in sources_info:
                    st.markdown(f"**{src['file']} (Page {src['page']})**")
                    st.caption(src["snippet"])

            st.session_state.messages.append({
                "role": "assistant",
                "content": response,
                "sources": sources_info,
            })

