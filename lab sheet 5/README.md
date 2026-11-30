# Lab Sheet 5 – Retrieval-Augmented Generation (RAG) Architecture

**Laboratory Session:** Lab 05 – Retrieval-Augmented Generation (RAG) Pipeline  
**Module:** PUSL3205 – Large Language Models and Generative AI  
**Summary:** Built an end-to-end local Retrieval-Augmented Generation (RAG) University AI Assistant using LangChain, ChromaDB, local Ollama models (`qwen3-embedding:0.6b` and `llama3.2:3b`), and Streamlit with dynamic multi-PDF upload support.

---

## 1. Objective

The purpose of this practical activity is to design and implement a local Retrieval-Augmented Generation (RAG) pipeline that grounds a Large Language Model (`llama3.2:3b`) in external institutional documents (*NSBM Computing Award Handbook*). By loading PDF documents, splitting them into overlapping text chunks, generating dense vector embeddings (`qwen3-embedding:0.6b`), and indexing them in a persistent ChromaDB vector database, the system retrieves relevant context at query time to answer student questions accurately with verifiable page citations and zero model retraining.

| Lab Sheet Requirement | File / Folder in Workspace |
| :--- | :--- |
| **1. Environment & Dependencies:** Python 3.12 environment and required RAG libraries | [`RAG/requirements.txt`](./RAG/requirements.txt) |
| **2. Source Document Storage:** University handbook PDF corpus | [`RAG/data/COMPUTING AWARD HANDBOOK_MOHE (2).pdf`](./RAG/data/COMPUTING%20AWARD%20HANDBOOK_MOHE%20(2).pdf) |
| **3. Document Ingestion & Vector Store:** PDF loader, chunker, and ChromaDB persistence | [`RAG/ingest.py`](./RAG/ingest.py), [`RAG/chroma_db/`](./RAG/chroma_db/) |
| **4. Vector Database Verification:** Inspect chunk count and run test similarity search | [`RAG/check_db.py`](./RAG/check_db.py) |
| **5. Terminal RAG Q&A Pipeline:** Interactive CLI assistant using LangChain & Ollama | [`RAG/rag_pipeline.py`](./RAG/rag_pipeline.py) |
| **6. Streamlit Web UI & Dynamic Multi-PDF Upload:** Web interface with sidebar PDF uploader & source citations | [`RAG/app.py`](./RAG/app.py) |
| **7. Screenshots & Summary Report:** Visual proof of CLI and Streamlit execution | [`screenshots/streamlit_app_ui.png`](./screenshots/streamlit_app_ui.png), [`screenshots/terminal_screenshot.png`](./screenshots/terminal_screenshot.png), [`RAG/Lab sheet 05 summary.docx`](./RAG/Lab%20sheet%2005%20summary.docx) |

---

## 2. Tasks and Implementation

### Step 1: Environment Setup & Local Ollama Models
- Configured a dedicated Python 3.12 environment with `langchain`, `langchain-community`, `langchain-ollama`, `langchain-chroma`, `chromadb`, `streamlit`, and `pymupdf` ([`RAG/requirements.txt`](./RAG/requirements.txt)).
- Pulled two local models via Ollama:
  - **Dense Embedding Model:** `qwen3-embedding:0.6b` (`639 MB`)
  - **Generative Chat LLM:** `llama3.2:3b` (`2.0 GB`)

### Step 2: Document Ingestion & Vector Store Creation ([`RAG/ingest.py`](./RAG/ingest.py))
- Used `PyMuPDFLoader` to extract text and page metadata from the 20-page [`RAG/data/COMPUTING AWARD HANDBOOK_MOHE (2).pdf`](./RAG/data/COMPUTING%20AWARD%20HANDBOOK_MOHE%20(2).pdf).
- Split the pages using `RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100, add_start_index=True)` into **60 overlapping text chunks**.
- Embedded all 60 chunks with `OllamaEmbeddings(model="qwen3-embedding:0.6b")` and persisted the HNSW index and SQLite metadata into [`RAG/chroma_db/`](./RAG/chroma_db/).

### Step 3: Vector Database Verification ([`RAG/check_db.py`](./RAG/check_db.py))
- Built [`RAG/check_db.py`](./RAG/check_db.py) to query the ChromaDB collection count (`60 chunks`) and perform a top-$k$ (`k=2`) similarity search with distance scores for the test query `"what is computer science?"`.

### Step 4: Terminal RAG Q&A Pipeline ([`RAG/rag_pipeline.py`](./RAG/rag_pipeline.py))
- Implemented an interactive CLI RAG pipeline using LangChain Expression Language (LCEL), retrieving the top `k=4` chunks from ChromaDB and injecting them into a strict context-grounded prompt passed to `ChatOllama(model="llama3.2:3b", temperature=0.2)`.

### Step 5: Streamlit Web Chat UI & Dynamic Multi-PDF Upload ([`RAG/app.py`](./RAG/app.py))
- Built the **University AI Assistant** web application in [`RAG/app.py`](./RAG/app.py) (`http://localhost:8501`).
- Completed the lab modification exercise by engineering a sidebar **Upload University PDF** component that saves newly uploaded PDFs to `RAG/data/`, chunks them (`600` chars / `100` overlap), embeds them, and appends them directly to the live ChromaDB collection.
- Added an expandable **View Retrieved Sources** panel beneath every response showing the exact filename, page number, and chunk snippet used.

---

## 3. Results and Evidence

- **Streamlit Web Application Screenshot:** [`screenshots/streamlit_app_ui.png`](./screenshots/streamlit_app_ui.png) (also in [`RAG/streamlit_app_ui.png`](./RAG/streamlit_app_ui.png))
- **Terminal Execution Screenshot:** [`screenshots/terminal_screenshot.png`](./screenshots/terminal_screenshot.png) (also in [`RAG/terminal_screenshot.png`](./RAG/terminal_screenshot.png))
- **Ingestion & Similarity Search Metrics:**
  - **Source PDF:** `COMPUTING AWARD HANDBOOK_MOHE (2).pdf` (`20 pages`) -> **`60 indexed chunks`** in ChromaDB.
  - **Top Similarity Match (`k=2`, Query: `"what is computer science?"`):** Matched **Page 11** (`Distance score: 0.9295`) detailing the *Bachelor of Science (Honours) in Computer Science* programme objectives.
- **Grounded Generation Output (`rag_pipeline.py` & `app.py`):**
  > *"According to the provided documents, the definition of Computer Science is not explicitly stated. However, the Bachelor of Science (Honours) in Computer Science program at NSBM Faculty of Computing is described as aiming to produce 'competent and well moulded computer professionals who have sound technical foundation in computer science and the ability to creatively apply computer and related technologies to practical problems.'"*

---

## 4. Observations

1. **Elimination of Hallucinations via Grounded Prompting:** Notice how the RAG assistant responded to `"what is computer science?"`: instead of inventing a generic textbook definition from pre-training memory, it explicitly stated that a general definition was not in the handbook and then quoted the exact NSBM BSc (Honours) programme objective from Page 11. Setting a low temperature (`0.2`) and instructing the model to rely strictly on retrieved context effectively curbed hallucination.
2. **Effect of Chunk Size and Overlap (`600` / `100`):** Academic handbooks contain structured degree tables, module codes, and multi-paragraph regulations. A `600`-character chunk size was large enough to preserve complete programme descriptions, while the `100`-character overlap prevented critical sentences at chunk boundaries from being severed.
3. **RAG vs. Fine-Tuning Trade-Off (Comparing Lab 4 and Lab 5):** Unlike Lab 04 (where updating a store policy required re-running LoRA training), our Streamlit multi-PDF uploader in Lab 05 allowed new university policy PDFs to be ingested into ChromaDB in seconds, immediately updating the assistant's knowledge base with verifiable page citations.

---

## 5. Learning Outcomes

- **End-to-End RAG Architecture:** Mastered the complete retrieval-augmented generation lifecycle: document loading (`PyMuPDFLoader`), recursive chunking (`RecursiveCharacterTextSplitter`), dense vector embedding (`qwen3-embedding:0.6b`), vector indexing (`ChromaDB`), and grounded synthesis (`llama3.2:3b`).
- **Vector Database Operations:** Learned how to persist, inspect, and query local HNSW vector collections and interpret vector distance scores.
- **Full-Stack AI Application Deployment:** Built an interactive Streamlit chat interface supporting session state, dynamic file ingestion, and transparent source attribution.

---

## 6. Folder Structure & How to Run

```text
lab sheet 5/
├── screenshots/                             # Portfolio screenshots of Streamlit UI and CLI execution
│   ├── streamlit_app_ui.png
│   └── terminal_screenshot.png
├── Lab sheet 5.pdf                          # Official lab instruction sheet
├── README.md                                # Lab documentation
└── RAG/                                     # Main RAG project workspace
    ├── app.py                               # Streamlit web chat assistant with multi-PDF uploader
    ├── check_db.py                          # ChromaDB verification & similarity search test script
    ├── ingest.py                            # PDF ingestion, chunking, and vector store script
    ├── rag_pipeline.py                      # Interactive terminal Q&A RAG pipeline
    ├── generate_doc.py                      # Script to generate Word summary report
    ├── Lab sheet 05 summary.docx            # Formatted Word summary report
    ├── requirements.txt                     # Python package dependencies
    ├── chroma_db/                           # Persistent ChromaDB vector store (60 chunks)
    └── data/                                # University PDF corpus
        └── COMPUTING AWARD HANDBOOK_MOHE (2).pdf
```

```powershell
cd "lab sheet 5\RAG"
.\rag_env\Scripts\Activate.ps1
python ingest.py
python check_db.py
python rag_pipeline.py
streamlit run app.py
```
