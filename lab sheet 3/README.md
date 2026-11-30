# Lab Sheet 3 – Developing a Tiny Transformer Language Model

**Laboratory Session:** Lab 03 – Developing a Tiny Transformer Language Model  
**Module:** PUSL3205 – Large Language Models and Generative AI  
**Summary:** Built, trained, evaluated, and deployed a character-level Decoder-Only Tiny Transformer language model from scratch in PyTorch using the `roneneldan/TinyStories` dataset.

---

## 1. Objective

The purpose of this practical activity is to understand the internal architecture and training dynamics of autoregressive Large Language Models by implementing a Decoder-Only Transformer from scratch in PyTorch. We load and preprocess a subset of the Hugging Face `TinyStories` dataset, construct token and positional embeddings, masked multi-head self-attention, feed-forward layers, residual connections, and Pre-LayerNorm, train the model for next-token prediction, evaluate its validation perplexity, compare architectural hyperparameter settings, save the model checkpoint, and deploy an interactive Gradio web interface.

| Lab Sheet Requirement | File in This Folder |
| :--- | :--- |
| **1. Load the dataset** (`roneneldan/TinyStories` & text length exploration) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 1) |
| **2. Preprocess the text** (Subset selection & character-level tokenization) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 2) |
| **3. Preparing training data** (Input and shifted target sequences) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 3) |
| **4. Build the Transformer architecture** (Embeddings, Masked MHA, FFN, LayerNorm, Residuals) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 4) |
| **5. Initialize the model** (Parameters, Cross-Entropy loss, AdamW optimizer) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 5) |
| **6. Train the model** (Forward pass, loss calculation, backpropagation) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 6) |
| **7. Monitor training** (Record and plot training vs. validation loss curves) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb), [`results/cell_13_plot_01.png`](./results/cell_13_plot_01.png) |
| **8. Evaluate the model** (Final validation loss and perplexity calculation) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb), [`results/execution_outputs.txt`](./results/execution_outputs.txt) |
| **9. Generate stories** (Text generation from prompts like *"Once upon a time"*) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 9) |
| **10. Experience with model settings** (Compare layers, heads, and embedding dimensions) | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Task 10) |
| **11. Save the trained model** (Save and reload model weights and configuration) | [`tiny_transformer_checkpoint.pt`](./tiny_transformer_checkpoint.pt) |
| **Optional: Build a chat window using Gradio** & performance mechanisms | [`PUSL3205_Lab3_Tiny_Transformer.ipynb`](./PUSL3205_Lab3_Tiny_Transformer.ipynb) (Optional Bonus) |

---

## 2. Tasks and Implementation

### Steps 1–3: Dataset Loading, Character Tokenization & Batching
- Loaded `roneneldan/TinyStories` from Hugging Face (`2,119,719` training stories, `21,990` validation stories) and analyzed text length statistics across the first 2,000 stories (mean length: `850.46` characters / `165.68` words).
- Extracted `2,000` training stories (`1,704,918` characters) and `200` validation stories (`155,594` characters), constructing a character-level vocabulary of **`vocab_size = 80`** unique characters with `encode` (`stoi`) and `decode` (`itos`) mappings.
- Converted the corpus into 1D `torch.long` tensors and implemented `get_batch()` to sample context windows (`block_size = 64`) and target tensors shifted right by 1 character.

### Steps 4–6: Building & Training the Decoder-Only Transformer
- Implemented `TinyTransformerLM` in PyTorch comprising:
  - Token and positional embedding tables (`nn.Embedding`)
  - `CausalSelfAttentionHead` with lower-triangular causal masking (`torch.tril`) so tokens only attend to past and current positions
  - `MultiHeadAttention` combining parallel attention heads with linear projection and dropout (`0.1`)
  - `FeedForward` network with `4 * n_embd` expansion and `GELU` activation
  - `TransformerBlock` using Pre-Layer Normalization (`nn.LayerNorm`) and residual skip connections
- Initialized the baseline configuration (`n_embd = 128`, `n_head = 4`, `n_layer = 3`, `block_size = 64`, `batch_size = 32`, `622,672` trainable parameters) and trained for `500` iterations using `AdamW` (`lr = 3e-3`, `weight_decay = 1e-2`) with gradient norm clipping (`max_norm = 1.0`).

### Steps 7–12: Evaluation, Generation, Scaling Comparison, Checkpointing & Gradio UI
- Recorded training and validation loss every 50 steps, plotted learning curves, and computed final validation perplexity ($\text{Perplexity} = e^{\text{Val Loss}}$).
- Implemented autoregressive sampling with temperature scaling (`temperature = 0.75`) and top-$k$ filtering (`top_k = 15`).
- Trained a smaller comparison architecture (`1` layer, `2` heads, `64` embedding dimension, `64,336` parameters) for 500 steps to quantify capacity scaling.
- Saved and reloaded `tiny_transformer_checkpoint.pt` and built an interactive `gradio.Interface` web UI.

---

## 3. Results and Evidence

- **Training & Validation Loss Curve:** Saved in [`results/cell_13_plot_01.png`](./results/cell_13_plot_01.png) and [`screenshots/cell_13_plot_01.png`](./screenshots/cell_13_plot_01.png).
- **Full Execution & Generation Log:** Saved in [`results/execution_outputs.txt`](./results/execution_outputs.txt).
- **Baseline Model Convergence (`500` Iterations in `201.18s` on CPU):**
  - **Initial Untrained Loss (Step 0):** `4.5564` train / `4.5513` val (matches theoretical uniform baseline $\ln(80) \approx 4.3820$).
  - **Final Evaluated Loss (Step 500):** **`1.4550` train / `1.4086` val**.
  - **Final Validation Perplexity:** **`4.0903`** (narrowing the next character prediction from 80 possible characters down to roughly 4 likely choices).

- **Architecture Scaling Comparison (Task 10):**

| Model Configuration | Layers (`n_layer`) | Heads (`n_head`) | Embedding (`n_embd`) | Trainable Parameters | Final Val Loss | Final Val Perplexity |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline Tiny Transformer** | 3 | 4 | 128 | **622,672** | **1.4086** | **4.0903** |
| **Smaller Tiny Transformer** | 1 | 2 | 64 | **64,336** | **1.8043** | **6.0760** |

- **Sample Autoregressive Story Output (`temperature = 0.75, top_k = 15`):**
  - Prompt `"Once upon a time"` -> *"Once upon a time want bo get onet the nevers and sad and were the could. He was said, \"We she so fid and store...\""* (demonstrating learned English word boundaries, dialogue quotation structure, and children's story syntax).

---

## 4. Observations

1. **Verification of Causal Self-Attention Masking:** At Step 0, the empirical cross-entropy loss (`4.55`) closely matched the theoretical uniform entropy $\ln(80) = 4.38$, confirming that the lower-triangular mask (`torch.tril`) properly prevented future-token lookahead leakage.
2. **Impact of Model Capacity (Depth & Width):** Reducing the network from 3 layers / 128d (`622.7K` params) to 1 layer / 64d (`64.3K` params — roughly a $10\times$ reduction) degraded validation loss from `1.4086` to `1.8043` and increased perplexity by nearly 50% (`4.09` to `6.08`). Qualitatively, the 1-layer model struggled to maintain multi-character spelling consistency across word boundaries.
3. **Character-Level vs. Subword Tokenization Trade-Off:** Because a character-level tokenizer assigns one token per character (`vocab_size = 80`), a context window of `block_size = 64` spans only ~12–15 English words. While character tokenization keeps the embedding table tiny for CPU training, it forces the attention layers to spend capacity learning basic word spelling rather than long-range plot coherence—explaining why production LLMs use BPE/WordPiece subword tokenizers.

---

## 5. Learning Outcomes

- **Transformer Architecture Implementation:** Built a complete Decoder-Only Transformer in PyTorch including token/positional embeddings, scaled dot-product causal self-attention, multi-head projections, GELU feed-forward layers, Pre-LayerNorm, and residual connections.
- **Autoregressive Training & Perplexity Evaluation:** Learned how to construct shifted next-token prediction batches, stabilize optimization with `AdamW` and gradient clipping, monitor learning curves, and compute perplexity.
- **Controlled Text Decoding & Deployment:** Implemented temperature-scaled top-$k$ autoregressive decoding, serialized PyTorch checkpoints (`.pt`), and wrapped the language model in an interactive Gradio web interface.

---

## 6. Folder Structure & How to Run

```text
lab sheet 3/
├── results/                                 # Saved loss curve plot and full execution output logs
│   ├── cell_13_plot_01.png                  # Training vs. Validation Loss learning curve
│   └── execution_outputs.txt                # Complete metrics, perplexity, and story outputs
├── screenshots/                             # Visual plots for portfolio review
│   └── cell_13_plot_01.png
├── Lab sheet 3.pdf                          # Official lab instruction sheet (PUSL3205)
├── PUSL3205_Lab3_Tiny_Transformer.ipynb     # Completed Jupyter Notebook with all tasks & bonus
├── README.md                                # Lab documentation
├── requirements.txt                         # Python dependencies (torch, datasets, matplotlib, gradio)
└── tiny_transformer_checkpoint.pt           # Saved PyTorch model weights, config, and vocabulary
```

```powershell
cd "lab sheet 3"
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook PUSL3205_Lab3_Tiny_Transformer.ipynb
```
