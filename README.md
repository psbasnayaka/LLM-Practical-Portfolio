# PUSL3205 – Large Language Models and Generative AI
## Individual Digital Practical Portfolio (`P1`)

**Module Code:** PUSL3205  
**Module Title:** Large Language Models and Generative AI (20 Credits)  
**Module Leader:** Ms. Thilini Bakmeedeniya  
**Assessment Element:** P1 – Individual Practical Portfolio (20%)  

---

## 1. Portfolio Overview

This repository serves as my individual digital portfolio documenting all practical laboratory activities completed throughout the **PUSL3205 Large Language Models and Generative AI** module. It demonstrates the progressive application of machine learning, neural language modeling, parameter-efficient fine-tuning (PEFT), Retrieval-Augmented Generation (RAG), and autonomous tool-using AI agents through hands-on implementation, empirical evaluation, and critical reflection.

Each laboratory folder is self-contained with:
- A structured **`README.md`** covering the **Laboratory Session**, **Objective**, **Tasks and Implementation**, **Results and Evidence**, **Observations**, and **Learning Outcomes**.
- Executed **Jupyter Notebooks (`.ipynb`)** and/or **Python/Web source scripts (`.py`, `.html`, `.js`, `.json`)**.
- Dedicated **`screenshots/`** and **`results/`** directories containing plots, execution logs, model outputs, and UI captures.
- A reproducible **`requirements.txt`** specifying package dependencies.

---

## 2. Repository Structure

```text
LLM-Practical-Portfolio/
│
├── README.md                                  # Master portfolio overview & navigation guide
├── Final-Reflection.md                        # Module-wide critical reflection on practical skills & learning
├── .gitignore                                 # Excludes virtual environments, caches, and local secrets
│
├── lab sheet 1/                               # Lab 01: Sentiment Analysis Using Traditional Machine Learning
│   ├── README.md
│   ├── PUSL3205_Lab1_Sentiment_Analysis.ipynb
│   ├── requirements.txt
│   ├── data/
│   └── screenshots/
│
├── lab sheet 2/                               # Lab 02: LLMs in Everyday Life (PocketPulse AI – Group 8)
│   ├── README.md
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   ├── group-activity/
│   │   ├── group-members.md
│   │   ├── activity-outcomes.md
│   │   └── discussion-summary.md
│   └── screenshots/
│
├── lab sheet 3/                               # Lab 03: Developing a Tiny Transformer Language Model
│   ├── README.md
│   ├── PUSL3205_Lab3_Tiny_Transformer.ipynb
│   ├── tiny_transformer_checkpoint.pt
│   ├── requirements.txt
│   ├── results/
│   └── screenshots/
│
├── lab sheet 4/                               # Lab 04: Fine-Tuning an LLM using LoRA / QLoRA
│   ├── README.md
│   ├── PUSL3205_Lab4_LoRA_FineTuning.ipynb
│   ├── requirements.txt
│   └── screenshots/
│
├── lab sheet 5/                               # Lab 05: Retrieval-Augmented Generation (RAG) Pipeline
│   ├── README.md
│   ├── screenshots/
│   └── RAG/
│       ├── app.py
│       ├── ingest.py
│       ├── check_db.py
│       ├── rag_pipeline.py
│       ├── requirements.txt
│       ├── streamlit_app_ui.png
│       └── terminal_screenshot.png
│
└── lab sheet 6/                               # Lab 06: Building a Tool-Using AI Agent with Ollama & n8n
    ├── README.md
    ├── agent_calc.py
    ├── agent_multi_tools.py
    ├── agent_memory_rag.py
    ├── agent_google_calendar.py
    ├── agent_university_assistant.py
    ├── part_e_n8n_calendar_workflow.json
    ├── exercise_university_assistant_n8n_workflow.json
    ├── start_n8n.ps1
    └── screenshots/
```

---

## 3. Summary of Laboratory Activities

| Lab Session | Title & Core Focus | Key Technologies & Models | Primary Deliverables & Results |
| :--- | :--- | :--- | :--- |
| **[Lab 01](./lab%20sheet%201/README.md)** | **Sentiment Analysis Using Traditional Machine Learning** | Python, Scikit-learn, NLTK, Pandas, Matplotlib, BOW, TF-IDF, Logistic Regression, LinearSVC | Trained binary classifiers on 3,000 UCI reviews (Amazon, IMDb, Yelp). Achieved **83.33% accuracy** (TF-IDF + Logistic Regression) and analyzed unigram failure modes on negation and contrast sentences. |
| **[Lab 02](./lab%20sheet%202/README.md)** | **AI in Everyday Challenges (Group 8: The Budget-Challenged Student)** | LLM Co-Design, HTML5, CSS3, Vanilla JS, Regex NLP Parser | Designed **PocketPulse AI**, an interactive mobile prototype featuring natural language multi-expense logging, a live Daily Safe-to-Spend gauge, and an Invisible Micro-Leak Detector (`>20%` threshold). |
| **[Lab 03](./lab%20sheet%203/README.md)** | **Developing a Tiny Transformer Language Model** | PyTorch, Hugging Face `datasets` (`TinyStories`), Character Tokenizer, Masked Multi-Head Attention, Gradio | Implemented a decoder-only Transformer (`622,672` parameters) from scratch. Reduced validation loss from `4.55` to **`1.4086` (Perplexity: `4.09`)**, compared architecture scaling (`3L/4H/128d` vs `1L/2H/64d`), and built a Gradio UI. |
| **[Lab 04](./lab%20sheet%204/README.md)** | **Fine-Tuning an LLM using LoRA / QLoRA** | Hugging Face `transformers`, `peft`, `trl` (`SFTTrainer`), `bitsandbytes`, `SmolLM2-360M-Instruct` | Created a 36-pair domain Q&A dataset (*UniTech Campus Store*). Configured LoRA (`r=8, alpha=16`) training only **0.45% (`1.64M`)** of parameters. Demonstrated accurate domain recall across seen and unseen test queries vs. the base model. |
| **[Lab 05](./lab%20sheet%205/README.md)** | **Retrieval-Augmented Generation (RAG) Architecture** | Ollama (`llama3.2:3b`, `qwen3-embedding:0.6b`), LangChain, ChromaDB, PyMuPDF, Streamlit | Indexed the 20-page NSBM Computing Award Handbook into **60 vector chunks** in ChromaDB. Built both a CLI Q&A pipeline and a Streamlit web app with dynamic multi-PDF upload and expandable page citations. |
| **[Lab 06](./lab%20sheet%206/README.md)** | **Building a Tool-Using AI Agent with Ollama & n8n** | Ollama (`llama3.2:3b`), LangChain `@tool`, PyAutoGUI, SQLite, ChromaDB, Google Calendar API, Docker, n8n | Built progressive tool-calling agents: Desktop Calculator, 6-tool OS automation, SQLite long-term memory + RAG, Google Calendar scheduling, n8n Docker workflows, and an end-to-end **Intelligent University Assistant**. |

---

## 4. Quick Navigation to Required Documentation

- **Lab 01 Documentation:** [`lab sheet 1/README.md`](./lab%20sheet%201/README.md)
- **Lab 02 Documentation & Group Activity:** [`lab sheet 2/README.md`](./lab%20sheet%202/README.md) | [`lab sheet 2/group-activity/`](./lab%20sheet%202/group-activity/)
- **Lab 03 Documentation:** [`lab sheet 3/README.md`](./lab%20sheet%203/README.md)
- **Lab 04 Documentation:** [`lab sheet 4/README.md`](./lab%20sheet%204/README.md)
- **Lab 05 Documentation:** [`lab sheet 5/README.md`](./lab%20sheet%205/README.md)
- **Lab 06 Documentation:** [`lab sheet 6/README.md`](./lab%20sheet%206/README.md)
- **Module-Wide Final Reflection:** [`Final-Reflection.md`](./Final-Reflection.md)
