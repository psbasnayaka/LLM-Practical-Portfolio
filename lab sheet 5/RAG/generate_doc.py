import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_code_block(doc, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F4F5F7")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(code_text.strip())
    run.font.name = "Consolas"
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_callout(doc, text, title="NOTE"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "EBF3FA")
    set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    title_run = p.add_run(f"[{title}] ")
    title_run.bold = True
    title_run.font.name = "Segoe UI"
    title_run.font.size = Pt(10)
    title_run.font.color.rgb = RGBColor(27, 85, 155)
    body_run = p.add_run(text)
    body_run.font.name = "Segoe UI"
    body_run.font.size = Pt(10)
    body_run.font.color.rgb = RGBColor(20, 35, 60)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def build_document():
    doc = docx.Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Styles
    navy = RGBColor(27, 54, 93)
    dark_gray = RGBColor(51, 65, 85)
    
    # Title
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(4)
    title_run = title_p.add_run("Lab sheet 05 summary")
    title_run.font.name = "Segoe UI"
    title_run.font.size = Pt(26)
    title_run.bold = True
    title_run.font.color.rgb = navy

    # Subtitle
    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(16)
    sub_run = sub_p.add_run("Implementation of an End-to-End RAG Architecture using LangChain, ChromaDB, Ollama, and Streamlit")
    sub_run.font.name = "Segoe UI Semibold"
    sub_run.font.size = Pt(13)
    sub_run.font.color.rgb = RGBColor(100, 116, 139)

    # Metadata Table
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Module", "PUSL 3205 - Large Language Models and Generative AI"),
        ("Lab Topic", "RAG (Retrieval-Augmented Generation) Architecture"),
        ("Models Used", "Embedding: Qwen3 Embedding 0.6B | LLM: Llama 3.2 3B (via Ollama)"),
        ("Vector DB & UI", "ChromaDB (Local persistent store) | Streamlit (Web interface)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(1.8)
        c1.width = Inches(4.7)
        set_cell_background(c0, "F1F5F9")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, top=60, bottom=60, left=100, right=100)
        set_cell_margins(c1, top=60, bottom=60, left=100, right=100)
        p0 = c0.paragraphs[0]
        p0.add_run(k).bold = True
        p0.runs[0].font.name = "Segoe UI"
        p0.runs[0].font.size = Pt(9.5)
        p0.runs[0].font.color.rgb = navy
        p1 = c1.paragraphs[0]
        p1.add_run(v)
        p1.runs[0].font.name = "Segoe UI"
        p1.runs[0].font.size = Pt(9.5)
        p1.runs[0].font.color.rgb = dark_gray

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 1
    h1 = doc.add_heading("1. Executive Summary & Lab Objectives", level=1)
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(6)
    
    p = doc.add_paragraph(
        "This laboratory report documents the complete, step-by-step implementation of a Retrieval-Augmented "
        "Generation (RAG) system as specified in Lab Sheet 5. The goal of this practical is to build a University "
        "Knowledge Assistant capable of ingesting official academic handbooks (PDF format), segmenting the text "
        "into overlapping chunks, calculating vector embeddings, storing them in a local persistent ChromaDB vector database, "
        "and enabling grounded conversational question answering via both a terminal CLI and an interactive Streamlit web interface."
    )
    p.paragraph_format.line_spacing = 1.25

    p_obj = doc.add_paragraph()
    p_obj.paragraph_format.line_spacing = 1.25
    p_obj.add_run("The core objectives achieved in this practical include:\n").bold = True
    bullets = [
        ("Environment Configuration: ", "Setting up a Python 3.12 virtual environment (rag_env) and locking all required dependencies into requirements.txt."),
        ("Document Ingestion (ingest.py): ", "Loading raw academic handbooks from data/, splitting content into semantic chunks, and creating local vector embeddings."),
        ("Ollama Local LLM & Embedding Setup: ", "Serving qwen3-embedding:0.6b for embedding and llama3.2:3b for generation without relying on external cloud APIs."),
        ("Vector Database Persistence (chroma_db/): ", "Storing 60 indexed text chunks with page-level metadata into an embedded ChromaDB store."),
        ("Terminal Interaction (rag_pipeline.py): ", "Implementing an interactive CLI assistant verifying grounded retrieval against academic questions."),
        ("Streamlit Web Application (app.py): ", "Building a user-friendly chat assistant with transparent source citations and dynamic PDF upload capability.")
    ]
    for b_title, b_desc in bullets:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_after = Pt(3)
        bp.paragraph_format.line_spacing = 1.15
        r1 = bp.add_run(b_title)
        r1.bold = True
        r1.font.name = "Segoe UI"
        r1.font.size = Pt(10)
        r2 = bp.add_run(b_desc)
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(10)

    # Section 2
    h2 = doc.add_heading("2. System Architecture & RAG Pipeline Flow", level=1)
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(6)

    doc.add_paragraph(
        "The RAG architecture addresses the hallucination problem inherent in standard Large Language Models "
        "by conditioning generation strictly on relevant retrieved document excerpts. The workflow consists of two main cycles:"
    )

    flow_table = doc.add_table(rows=5, cols=3)
    flow_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Stage", "Technology / Tool", "Function & Parameters"]
    hdr_row = flow_table.rows[0]
    for i, title in enumerate(headers):
        cell = hdr_row.cells[i]
        set_cell_background(cell, "1B365D")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        cp = cell.paragraphs[0]
        run = cp.add_run(title)
        run.bold = True
        run.font.name = "Segoe UI"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)

    stages = [
        ("1. Document Loading", "PyMuPDFLoader (pymupdf)", "Extracts raw text and metadata (page numbers, source path) across 20 pages of Computing Award Handbook."),
        ("2. Text Chunking", "RecursiveCharacterTextSplitter", "Splits text into chunks of 600 characters with 100 character overlap (add_start_index=True), generating 60 chunks."),
        ("3. Embedding & Store", "OllamaEmbeddings + ChromaDB", "Converts chunks into 1024-dim dense vectors using qwen3-embedding:0.6b and saves to chroma_db/ directory."),
        ("4. Retrieval & QA", "ChatOllama (llama3.2:3b) + Streamlit", "Retrieves top 4 matching chunks via cosine similarity, constructs augmented prompt, and outputs grounded response.")
    ]
    for row_idx, data in enumerate(stages, 1):
        row = flow_table.rows[row_idx]
        bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(data):
            cell = row.cells[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            run = p.add_run(text)
            run.font.name = "Segoe UI"
            run.font.size = Pt(9)
            if col_idx == 0:
                run.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # Section 3
    h3 = doc.add_heading("3. Environment Setup & Dependency Management", level=1)
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(6)

    doc.add_paragraph(
        "Following Step 4 through 8 of the lab sheet, the Python virtual environment and dependencies were created "
        "using Windows PowerShell:"
    )

    add_code_block(doc, 
        "# 1. Create Python 3.12 virtual environment\n"
        "py -3.12 -m venv rag_env\n\n"
        "# 2. Activate virtual environment\n"
        ".\\rag_env\\Scripts\\Activate.ps1\n\n"
        "# 3. Upgrade pip and install libraries\n"
        "python -m pip install --upgrade pip\n"
        "pip install langchain langchain-community langchain-ollama langchain-chroma chromadb streamlit pymupdf python-docx sentence-transformers python-dotenv\n\n"
        "# 4. Check ChromaDB installation\n"
        "python -c \"import chromadb; print ('ChromaDB installed successfully')\"\n\n"
        "# 5. Pull local Ollama models\n"
        "ollama pull qwen3-embedding:0.6b\n"
        "ollama pull llama3.2:3b"
    )

    doc.add_paragraph("Verification output obtained during setup:")
    add_code_block(doc,
        "ChromaDB installed successfully\n\n"
        "Ollama Models Verified:\n"
        "NAME                    ID              SIZE      MODIFIED\n"
        "qwen3-embedding:0.6b    ac6da0dfba84    639 MB    Available\n"
        "llama3.2:3b             a80c4f17acd5    2.0 GB    Available"
    )

    # Section 4
    h4 = doc.add_heading("4. Document Ingestion Phase (ingest.py)", level=1)
    h4.paragraph_format.space_before = Pt(14)
    h4.paragraph_format.space_after = Pt(6)

    doc.add_paragraph(
        "The ingest.py script serves as the ETL (Extract, Transform, Load) pipeline for the RAG architecture. "
        "It scans the data/ folder for PDF handbooks, parses their pages, divides them into optimal segments, and populates the vector store."
    )

    doc.add_heading("Ingestion Algorithm Implementation Details:", level=2)
    doc.add_paragraph(
        "• Automatic PDF Discovery: Discovers any PDF in data/ while automatically ignoring lab instruction sheets to prevent non-academic data pollution.\n"
        "• Chunking Strategy: Uses RecursiveCharacterTextSplitter with chunk_size=600 and chunk_overlap=100. Chunk overlap ensures semantic continuity across chunk borders.\n"
        "• Hardware Incompatibility Fix (CUDA Fallback): When testing the embedding model, the local NVIDIA GPU threw a PTX compiler incompatibility error. "
        "To ensure 100% stability, an automated fallback to CPU mode (num_gpu=0) was integrated directly into the script."
    )

    doc.add_heading("Execution Command:", level=2)
    add_code_block(doc, "python ingest.py")

    doc.add_heading("Actual Execution Output:", level=2)
    add_code_block(doc,
        "Found 1 PDF document(s) in './data':\n"
        " - COMPUTING AWARD HANDBOOK_MOHE (2).pdf\n\n"
        "Loading: COMPUTING AWARD HANDBOOK_MOHE (2).pdf...\n"
        "  Loaded 20 page(s).\n\n"
        "Total pages loaded: 20\n\n"
        "Splitting text into chunks...\n"
        "Generated 60 text chunk(s).\n\n"
        "Generating embeddings using Ollama model: 'qwen3-embedding:0.6b'...\n"
        "Target ChromaDB directory: './chroma_db'\n\n"
        "Document ingestion completed successfully!\n"
        "Vector store persisted to: D:\\progammig languages\\llm\\lab sheet 5\\RAG\\chroma_db"
    )

    add_callout(doc, 
        "All 20 pages of the official handbook were successfully transformed into 60 vector embeddings and saved into the SQLite-backed Chroma database.",
        "INGESTION RESULT"
    )

    # Section 5
    h5 = doc.add_heading("5. Vector Store & Retrieval Verification (check_db.py)", level=1)
    h5.paragraph_format.space_before = Pt(14)
    h5.paragraph_format.space_after = Pt(6)

    doc.add_paragraph(
        "To rigorously verify the vector database before proceeding to UI development, a standalone verification "
        "script check_db.py was executed to inspect collection metadata, inspect sample chunk payloads, and perform a test query."
    )

    doc.add_heading("Execution Command:", level=2)
    add_code_block(doc, "python check_db.py")

    doc.add_heading("Actual Verification Output:", level=2)
    add_code_block(doc,
        "============================================================\n"
        "DATABASE SUMMARY\n"
        "  Persist Directory : D:\\progammig languages\\llm\\lab sheet 5\\RAG\\chroma_db\n"
        "  Collection Name   : langchain\n"
        "  Total Chunks      : 60\n"
        "============================================================\n\n"
        "SAMPLE CHUNK FROM DATABASE:\n"
        "  ID       : dda1e9fd-a900-4d76-a94b-960b64a8eb79\n"
        "  Metadata : {'page': 0, 'source': './data\\\\COMPUTING AWARD HANDBOOK_MOHE (2).pdf', 'start_index': 0}\n"
        "  Content  : COMPUTING AWARDS HANDBOOK \n"
        "             NSBM|Faculty of Computing ...\n"
        "============================================================\n\n"
        "TEST SIMILARITY SEARCH\n"
        "Query: 'what is computer science?'\n\n"
        "Result 1 (Distance score: 0.9295):\n"
        "  Source : COMPUTING AWARD HANDBOOK_MOHE (2).pdf (Page 11)\n"
        "  Content:\n"
        "    Bachelor of Science (Honours) in Computer Science\n"
        "    BSc (Honours) in Computer Science Program at NSBM Faculty of Computing is carefully designed in line\n"
        "    with the latest ACM and IEEE guidelines for Computer Science undergraduate awards and aims to produce\n"
        "    competent and well moulded computer professionals who have sound technical foundation in computer\n"
        "    science and the ability to creatively apply computer and related technologies to practical problems.\n"
        "------------------------------------------------------------"
    )

    # Section 6
    h6 = doc.add_heading("6. Terminal RAG Pipeline (rag_pipeline.py)", level=1)
    h6.paragraph_format.space_before = Pt(14)
    h6.paragraph_format.space_after = Pt(6)

    doc.add_paragraph(
        "As outlined on Page 2 and 3 of Lab Sheet 5, a terminal command-line assistant was developed. "
        "The script links the ChromaDB retriever to Llama 3.2 3B using LangChain Expression Language (LCEL)."
    )

    doc.add_heading("Execution Command:", level=2)
    add_code_block(doc, "python rag_pipeline.py")

    doc.add_heading("Actual Q&A Output from Terminal:", level=2)
    add_code_block(doc,
        "Ask a university question (or exit): what is computer science?\n\n"
        "Answer: According to the provided documents, the definition of Computer Science is not explicitly stated.\n"
        "However, the Bachelor of Science (Honours) in Computer Science program at NSBM Faculty of Computing is\n"
        "described as aiming to produce \"competent and well moulded computer professionals who have sound technical\n"
        "foundation in computer science and the ability to creatively apply computer and related technologies to\n"
        "practical problems.\"\n\n"
        "This suggests that the program focuses on the technical foundation of computer science, but the exact\n"
        "definition of computer science is not provided."
    )

    # Section 7
    h7 = doc.add_heading("7. Streamlit Web Chat Interface (app.py)", level=1)
    h7.paragraph_format.space_before = Pt(14)
    h7.paragraph_format.space_after = Pt(6)

    doc.add_paragraph(
        "Following Page 4 of the lab sheet, a rich web interface titled 'University AI Assistant' was implemented "
        "using Streamlit. The application features full conversation history, responsive chat bubbles, expandable source citations, "
        "and a real-time document upload sidebar to dynamically expand the knowledge base."
    )

    doc.add_heading("Command to Launch Web App:", level=2)
    add_code_block(doc, "streamlit run app.py")

    # Embed Screenshot 1 (Terminal)
    img1_path = "terminal_screenshot.png"
    if os.path.exists(img1_path):
        doc.add_heading("Figure 1: PowerShell Terminal Launching Streamlit Server", level=2)
        doc.add_picture(img1_path, width=Inches(6.2))
        cp1 = doc.add_paragraph("Screenshot showing the successful startup of the Streamlit server on http://localhost:8501 inside the rag_env environment.")
        cp1.paragraph_format.space_after = Pt(12)
        cp1.runs[0].font.size = Pt(9)
        cp1.runs[0].font.italic = True

    # Embed Screenshot 2 (Browser UI)
    img2_path = "streamlit_app_ui.png"
    if os.path.exists(img2_path):
        doc.add_heading("Figure 2: Running University AI Assistant in the Web Browser", level=2)
        doc.add_picture(img2_path, width=Inches(6.2))
        cp2 = doc.add_paragraph("Web interface showing the Knowledge Base sidebar (60 chunks indexed), the question 'What is computer science?', the grounded answer generated by Llama 3.2 3B, and the source citation tray.")
        cp2.paragraph_format.space_after = Pt(12)
        cp2.runs[0].font.size = Pt(9)
        cp2.runs[0].font.italic = True

    doc.add_heading("Key Features Implemented in the Web App:", level=2)
    ui_features = [
        ("Grounded Answers: ", "The assistant synthesizes answers using only retrieved excerpts from the Computing Award Handbook."),
        ("Explainability & Citations: ", "The 'View Retrieved Sources' accordion reveals the exact document name, page number, and text snippet behind each answer."),
        ("Dynamic Ingestion (Lab Sheet Task): ", "Users can upload any new university PDF via the sidebar. The app splits and embeds it immediately, increasing the chunk count without requiring a server reboot."),
        ("Session State Management: ", "Maintains full conversation history so users can review previous questions and answers during their session.")
    ]
    for feat_title, feat_desc in ui_features:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        r1 = p.add_run(feat_title)
        r1.bold = True
        r1.font.name = "Segoe UI"
        r1.font.size = Pt(10)
        r2 = p.add_run(feat_desc)
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(10)

    # Section 8
    h8 = doc.add_heading("8. Summary Table of Project Deliverables", level=1)
    h8.paragraph_format.space_before = Pt(14)
    h8.paragraph_format.space_after = Pt(6)

    deliv_table = doc.add_table(rows=6, cols=3)
    deliv_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    deliv_headers = ["File / Artifact", "Role in RAG Pipeline", "Status"]
    d_hdr_row = deliv_table.rows[0]
    for i, title in enumerate(deliv_headers):
        cell = d_hdr_row.cells[i]
        set_cell_background(cell, "1B365D")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        cp = cell.paragraphs[0]
        run = cp.add_run(title)
        run.bold = True
        run.font.name = "Segoe UI"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)

    delivs = [
        ("ingest.py", "Extracts PDFs from data/, chunks text, generates embeddings, stores in ChromaDB", "Completed & Verified"),
        ("check_db.py", "Inspects ChromaDB SQLite data, counts chunks, runs verification query", "Completed & Verified"),
        ("rag_pipeline.py", "Command-line interactive chat assistant using Llama 3.2 3B", "Completed & Verified"),
        ("app.py", "Streamlit web chat UI with sidebar PDF uploader and source inspect expander", "Completed & Running"),
        ("requirements.txt", "Pinned Python dependencies for the complete RAG environment", "Completed & Locked")
    ]
    for row_idx, data in enumerate(delivs, 1):
        row = deliv_table.rows[row_idx]
        bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(data):
            cell = row.cells[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            run = p.add_run(text)
            run.font.name = "Segoe UI"
            run.font.size = Pt(9)
            if col_idx == 0:
                run.bold = True
            elif col_idx == 2:
                run.font.color.rgb = RGBColor(16, 128, 64)
                run.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    # Section 9
    h9 = doc.add_heading("9. Key Takeaways & Advanced RAG Discussion", level=1)
    h9.paragraph_format.space_before = Pt(14)
    h9.paragraph_format.space_after = Pt(6)

    doc.add_paragraph(
        "Lab Sheet 5 provides hands-on mastery of fundamental Naive RAG architecture. "
        "Through this implementation, several critical engineering insights were demonstrated:"
    )

    takeaways = [
        ("Chunking granularity matters: ", "Fixed chunking (600 chars) ensures LLM context window efficiency, but multi-page structural elements (e.g. course tables) may span across boundaries, motivating hierarchical chunking in advanced systems."),
        ("Hallucination mitigation: ", "By structuring the system prompt to explicitly acknowledge missing facts, the LLM abstained from fabricating definitions that were not explicitly in the Computing Award Handbook."),
        ("Edge computing & privacy: ", "By deploying Ollama locally with Qwen3-Embedding and Llama 3.2 3B, the entire pipeline operates with 100% data privacy without sending university documents to external third-party APIs.")
    ]
    for t_title, t_desc in takeaways:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(4)
        r1 = p.add_run(t_title)
        r1.bold = True
        r1.font.name = "Segoe UI"
        r1.font.size = Pt(10)
        r2 = p.add_run(t_desc)
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(10)

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Lab sheet 05 summary.docx")
    doc.save(output_path)
    print(f"Document successfully created at: {output_path}")

if __name__ == "__main__":
    build_document()
