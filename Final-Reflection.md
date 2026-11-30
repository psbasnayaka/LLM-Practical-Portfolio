# Final Reflection – PUSL3205 Practical Portfolio

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Assessment:** P1 – Individual Practical Portfolio (20%)  

---

## 1. Evolution of Practical Understanding Across the Module

Completing the six progressive laboratory sessions in **PUSL3205** provided a hands-on journey through the entire technical evolution of modern Natural Language Processing (NLP) and Generative AI—moving from classical statistical feature engineering to neural transformer architectures, domain adaptation, grounded retrieval systems, and autonomous tool-using agents.

1. **From Bag-of-Words to Contextual Attention (Lab 1 vs. Lab 3):**
   In **Lab 01**, I built traditional sentiment classifiers using Bag-of-Words (BOW) and TF-IDF with Logistic Regression and LinearSVC on the 3,000-sentence UCI dataset. While TF-IDF achieved **83.33% test accuracy**, custom testing exposed a fundamental structural flaw: unigram representations discard word order and compositional semantics. Phrases like *"Not bad at all"* were misclassified as negative because `"bad"` carried a heavy negative weight independently of `"not"`, and contrast sentences (*"I wanted to love this restaurant... but the food was cold"*) failed due to positive lexical bias.  
   Transitioning to **Lab 03** directly showed how the **Transformer architecture** resolves this limitation. By implementing causal masked multi-head self-attention (`CausalSelfAttentionHead`) and learned positional embeddings from scratch in PyTorch on the `TinyStories` corpus, I observed how tokens dynamically route contextual information across sequence positions (`block_size = 64`). Watching validation loss drop from `4.5513` (random uniform guessing across 80 characters) to **`1.4086` (Perplexity: `4.0903`)** solidified my understanding of autoregressive pre-training, residual connections, Pre-LayerNorm, and architectural scaling laws.

2. **Adapting Pre-Trained Models: Fine-Tuning vs. RAG (Lab 4 vs. Lab 5):**
   A central engineering question in applied AI is how to specialize a general-purpose LLM for a private domain. **Lab 04** and **Lab 05** allowed me to implement and compare both dominant paradigms side by side:
   - In **Lab 04**, I used **Parameter-Efficient Fine-Tuning (LoRA / QLoRA)** via Hugging Face `peft` and `trl.SFTTrainer` to adapt `SmolLM2-360M-Instruct` to a 36-pair *UniTech Campus Store* dataset. By injecting low-rank adaptation matrices (`r = 8, lora_alpha = 16`) into the attention projections (`q_proj`, `k_proj`, `v_proj`, `o_proj`), I trained only **0.4508% (`1,638,400`)** of the model's `363.46M` parameters. While the fine-tuned model successfully internalized store hours, repair prices, and consistent customer-support tone, I also observed that encoding rapidly changing factual knowledge into model weights requires retraining and carries hallucination risks when hyper-specific numbers are queried.
   - In **Lab 05**, I built a **Retrieval-Augmented Generation (RAG)** pipeline over the 20-page *NSBM Computing Award Handbook* using `PyMuPDFLoader`, `RecursiveCharacterTextSplitter` (`chunk_size = 600, chunk_overlap = 100`), `qwen3-embedding:0.6b`, ChromaDB (`60 chunks`), and `llama3.2:3b`. Grounding generation in retrieved document chunks eliminated parametric hallucination, provided verifiable page-level citations in a Streamlit UI, and allowed instant knowledge updates via dynamic PDF uploads without touching model weights.

3. **From Passive Text Generators to Autonomous Tool-Using Agents (Lab 2 & Lab 6):**
   In **Lab 02**, I explored human-AI co-design by partnering with an LLM to conceptualize and prototype **PocketPulse AI** for budget-challenged students, translating user pain points into an interactive micro-expense parser and leak detector. Finally, **Lab 06** bridged passive Q&A and real-world software execution. By binding structured Python tools (`@tool`) and **n8n** workflow nodes to a local `llama3.2:3b` model via Ollama, I transformed the LLM into a reasoning engine capable of launching desktop applications (`pyautogui`), persisting user state in **SQLite**, querying **ChromaDB**, managing **Google Calendar** schedules, and orchestrating a 7-tool **Intelligent University Assistant**.

---

## 2. Key Technical Challenges Encountered and How I Solved Them

| Lab Session | Technical Challenge Encountered | Engineering Solution Implemented |
| :--- | :--- | :--- |
| **Lab 01 (ML Sentiment)** | Preventing data leakage between training and test splits during vocabulary construction, and diagnosing false positives on mixed-sentiment sentences. | Fitted `CountVectorizer` and `TfidfVectorizer` strictly on `X_train` (`2,400` rows) before calling `.transform()` on `X_test` (`600` rows). Designed targeted adversarial test sentences to empirically document unigram negation blindness. |
| **Lab 03 (Tiny Transformer)** | Training instability and hardware latency when training a multi-layer Transformer on CPU, plus repetitive character loops during greedy text generation. | Added Pre-Layer Normalization (`nn.LayerNorm`), residual skip connections, and gradient norm clipping (`max_norm = 1.0`). Replaced greedy decoding with temperature scaling (`0.75`) and top-$k$ sampling (`k = 15`) to produce coherent story text. |
| **Lab 04 (LoRA / QLoRA)** | Running fine-tuning on a local machine without an active CUDA GPU (`CUDA Available: False`, `7.77 GB` system RAM), where standard `bitsandbytes` 4-bit quantization defaults to GPU kernels. | Wrote hardware-aware initialization logic that automatically uses 4-bit NF4 `BitsAndBytesConfig` when CUDA is detected, and cleanly falls back to CPU-compatible `torch.float32` with low-rank `LoraConfig` (`r = 8`) and gradient accumulation (`steps = 2`). |
| **Lab 05 (RAG Pipeline)** | Selecting chunk boundaries so academic handbook tables and degree requirements were not cut mid-sentence, and handling local GPU/VRAM limits when running both an embedding model and an LLM simultaneously in Ollama. | Tuned `RecursiveCharacterTextSplitter` to `chunk_size = 600` with a `100`-character sliding window overlap (`60 chunks` total) and configured `num_gpu = 0` fallback in `OllamaEmbeddings` and `ChatOllama` for rock-solid local execution. |
| **Lab 06 (AI Agents & n8n)** | Enabling a Dockerized n8n container to communicate with the host Windows Ollama server, and ensuring Google Calendar agent scripts remain runnable offline when OAuth tokens expire. | Configured n8n's Ollama credentials to use `http://host.docker.internal:11434` and engineered a dual-mode Google Calendar tool that authenticates via OAuth 2.0 (`credentials.json`) online while providing a seamless local JSON calendar store (`local_calendar_events.json`) fallback. |

---

## 3. Summary of Practical Competencies Gained

Through this practical portfolio, I have developed end-to-end proficiency in:
- **Classical & Neural NLP Foundations:** Text preprocessing, TF-IDF vectorization, character/subword tokenization, causal self-attention masking, and perplexity evaluation.
- **Parameter-Efficient Fine-Tuning (PEFT):** Dataset curation in ChatML format, LoRA/QLoRA adapter configuration (`peft`), supervised fine-tuning (`trl.SFTTrainer`), and comparative evaluation on seen vs. unseen prompts.
- **RAG System Engineering:** PDF ingestion, recursive chunking strategies, dense vector indexing in **ChromaDB**, grounded prompt engineering, citation tracking, and full-stack deployment with **Streamlit**.
- **Agentic AI & Workflow Automation:** Structured tool/function calling in **LangChain**, dual short-term/long-term agent memory (**SQLite**), API orchestration (**Google Workspace**), and low-code visual agent deployment with **Docker and n8n**.
- **Responsible & Reproducible AI Practice:** Managing isolated Python environments, documenting empirical failure modes honestly, and balancing model capability against compute, privacy, and latency constraints.
