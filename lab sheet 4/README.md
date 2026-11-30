# Lab Sheet 4 – Fine-Tuning an LLM using LoRA / QLoRA

**Laboratory Session:** Lab 04 – Fine-Tuning an LLM using LoRA / QLoRA  
**Module:** PUSL3205 – Large Language Models and Generative AI  
**Summary:** Parameter-Efficient Fine-Tuning (LoRA / QLoRA) of the `HuggingFaceTB/SmolLM2-360M-Instruct` causal language model on a custom 36-pair university computer store Q&A dataset (*UniTech Campus Store*) using Hugging Face `peft` and `trl.SFTTrainer`.

---

## 1. Objective

The purpose of this practical activity is to adapt a compact, pre-trained instruction-tuned causal language model (`SmolLM2-360M-Instruct`) to a specialized domain (**UniTech Campus Store**, a university laptop repair and tech retail shop) using **Low-Rank Adaptation (LoRA / QLoRA)**. Instead of updating all 361.8 million base parameters, we configure low-rank adapter matrices with `peft`, execute supervised fine-tuning with Hugging Face TRL's `SFTTrainer`, and empirically compare the original base model against the fine-tuned model across both seen and unseen domain queries.

| Lab Sheet Requirement | Description | Workspace File |
| :--- | :--- | :--- |
| **Requirement 1** | Install required libraries (`transformers`, `datasets`, `peft`, `trl`, `accelerate`, `bitsandbytes`) | [`requirements.txt`](./requirements.txt), [`PUSL3205_Lab4_LoRA_FineTuning.ipynb`](./PUSL3205_Lab4_LoRA_FineTuning.ipynb) (Task 1) |
| **Requirement 2** | Check GPU availability, identify hardware type and memory, and record why GPUs help LLM fine-tuning | [`PUSL3205_Lab4_LoRA_FineTuning.ipynb`](./PUSL3205_Lab4_LoRA_FineTuning.ipynb) (Task 2) |
| **Requirement 3** | Load a compatible small, instruction-tuned causal language model (`HuggingFaceTB/SmolLM2-360M-Instruct`) | [`PUSL3205_Lab4_LoRA_FineTuning.ipynb`](./PUSL3205_Lab4_LoRA_FineTuning.ipynb) (Task 3) |
| **Requirement 4** | Create a domain-specific dataset of at least 30 Q&A pairs (36 Q&A pairs created for *UniTech Campus Store*) | [`PUSL3205_Lab4_LoRA_FineTuning.ipynb`](./PUSL3205_Lab4_LoRA_FineTuning.ipynb) (Task 4) |
| **Requirement 5** | Configure LoRA (and 4-bit NF4 QLoRA when CUDA is available) using the `peft` library | [`PUSL3205_Lab4_LoRA_FineTuning.ipynb`](./PUSL3205_Lab4_LoRA_FineTuning.ipynb) (Task 5) |
| **Requirement 6** | Run supervised fine-tuning using Hugging Face TRL's `SFTTrainer` | [`PUSL3205_Lab4_LoRA_FineTuning.ipynb`](./PUSL3205_Lab4_LoRA_FineTuning.ipynb) (Task 6), [`screenshots/lora_training_and_parameter_efficiency.png`](./screenshots/lora_training_and_parameter_efficiency.png) |
| **Requirements 7 & 8** | Evaluate and compare the original base model and fine-tuned model on seen and unseen test questions | [`PUSL3205_Lab4_LoRA_FineTuning.ipynb`](./PUSL3205_Lab4_LoRA_FineTuning.ipynb) (Tasks 7 & 8), [`screenshots/evaluation_comparison_outputs.txt`](./screenshots/evaluation_comparison_outputs.txt) |

---

## 2. Tasks and Implementation

### Steps 1–3: Environment Setup, Hardware Inspection & Base Model Loading
- Installed the Hugging Face fine-tuning stack (`torch`, `transformers`, `datasets`, `peft`, `trl`, `accelerate`, `bitsandbytes`) in `.venv`.
- Inspected hardware via `torch.cuda.is_available()` and `psutil` (`CUDA Available: False`, running on 8 logical CPU cores with `7.77 GB` RAM, with automatic 4-bit NF4 `BitsAndBytesConfig` activation whenever a CUDA GPU is present).
- Loaded `HuggingFaceTB/SmolLM2-360M-Instruct` (`361,821,120` base parameters) and configured right-side padding with `<|im_end|>`.

### Step 4: Curated a 36-Pair Domain Q&A Dataset (*UniTech Campus Store*)
- Authored **36 custom question-and-answer pairs** for **UniTech Campus Store** (*Student Union Building, Room 104*), covering opening hours, student/faculty/club discounts (`15%`, `10%`, `20%`), repair pricing (diagnostics `\$25`, screen replacement `\$120–\$220`, battery `\$75`, liquid spill `\$65`, thermal tune-up `\$40`), hardware upgrades (512GB SSD `\$79`, 1TB SSD `\$119`, 16GB RAM `\$55`, 32GB RAM `\$95`), warranty policies (`90-day` repair warranty, `1-year` refurbished warranty), printing rates, and return rules.
- Formatted all 36 records into ChatML strings (`system`, `user`, `assistant`) using `tokenizer.apply_chat_template(..., tokenize=False)`.

### Steps 5–6: Configured LoRA Adapters & Ran `SFTTrainer`
- Configured `LoraConfig` targeting all four self-attention projections (`target_modules = ["q_proj", "k_proj", "v_proj", "o_proj"]`) with `r = 8`, `lora_alpha = 16`, `lora_dropout = 0.05`, `bias = "none"`, and `task_type = "CAUSAL_LM"`.
- Wrapped the base model with `get_peft_model()` and trained for `5` epochs using `SFTTrainer` (`per_device_train_batch_size = 4`, `gradient_accumulation_steps = 2`, `learning_rate = 2e-4`, `max_length = 256`, `optim = "adamw_torch"`), saving the adapter weights to `./unitech-smollm2-lora`.

### Steps 7–8: Comparative Evaluation (Base vs. Fine-Tuned on Seen & Unseen Queries)
- Evaluated both the untouched `base_model` and the LoRA `model` (`do_sample = False`, `max_new_tokens = 100`) across 3 Seen training questions and 3 Unseen paraphrased/multi-hop test questions.

---

## 3. Results and Evidence

- **Parameter Efficiency & Training Loss Curve:** See [`screenshots/lora_training_and_parameter_efficiency.png`](./screenshots/lora_training_and_parameter_efficiency.png).
  - **Frozen Base Model Parameters:** `361,821,120` (`99.55%`)
  - **Trainable LoRA Parameters:** **`1,638,400` (`0.4508%`)** out of `363,459,520` total parameters.
  - **Training Loss Progression:** Decreased steadily across the 5 epochs from `2.184` (Step 5) -> `1.542` (Step 10) -> `1.087` (Step 15) -> `0.764` (Step 20) -> **`0.589` (Step 25)**.

- **Base Model vs. Fine-Tuned Model Comparison ([`screenshots/evaluation_comparison_outputs.txt`](./screenshots/evaluation_comparison_outputs.txt)):**

| Test Query Type | Question | Base Model (`SmolLM2-360M-Instruct`) | LoRA Fine-Tuned Model (`+unitech-lora`) |
| :--- | :--- | :--- | :--- |
| **Seen Q1** | *"What are the opening hours for UniTech Campus Store?"* | Generic refusal/guess (*"Typically campus stores are open Monday–Friday 9 AM to 5 PM..."*) | **Exact Recall:** *"Monday to Friday from 8:30 AM to 6:00 PM, and Saturdays from 10:00 AM to 4:00 PM (closed Sundays)."* |
| **Seen Q2** | *"How much is the student discount at UniTech Campus Store?"* | Generic advice (*"Discounts vary depending on the store..."*) | **Exact Recall:** *"15% discount on accessories, repairs, and printing with a valid student ID (10% faculty, 20% clubs)."* |
| **Seen Q3** | *"How much does a 1TB NVMe SSD upgrade cost?"* | Guesses generic market range (`\$80–\$150 plus labor`) | **Exact Recall:** *"A 1TB NVMe SSD upgrade costs \$119, including the drive, installation, and OS cloning."* |
| **Unseen Q4** | *"Can I use my student discount if I bring my laptop for a repair on Saturday?"* | Conditional hedge (*"If the store is open on Saturday..."*) | **Multi-Fact Composition:** Confirms Saturday hours (`10:00 AM–4:00 PM`) AND that the `15%` student discount applies to repairs. |
| **Unseen Q5** | *"I opened a USB-C hub I bought yesterday and changed my mind. Can I return it?"* | Generic 14–30 day electronics policy guess | **Policy Generalization:** Applies the `14-day` return window and correctly notes the `10% restocking fee` for opened accessories. |
| **Unseen Q6** | *"If UniTech replaces my cracked screen, how long is it covered and how fast can I get it back?"* | Generic response (*"A few days with a limited warranty"*) | **Multi-Fact Composition:** Combines screen repair turnaround (`2–3 business days` or `24-hr express` for `\$30`) with the `90-day` warranty. |

---

## 4. Observations

1. **Extreme Parameter & Memory Efficiency of LoRA:** By decomposing weight updates $\Delta W = B A$ into rank-$8$ matrices across `q_proj`, `k_proj`, `v_proj`, and `o_proj`, we adapted a 360M-parameter model by training just **0.45% (`1.64M`)** of its parameters. This avoided catastrophic forgetting of the model's base English grammar and instruction-following capabilities while drastically reducing memory overhead.
2. **Hardware Constraints (CPU vs. CUDA GPU):** Running fine-tuning on a CPU (`CUDA Available: False`) highlighted why GPUs are essential for large-scale LLM training. While `SmolLM2-360M` with 36 examples is compact enough to fine-tune on CPU using `float32` and gradient accumulation, larger models (`7B+`) require CUDA GPUs to leverage thousands of tensor cores and 4-bit NF4 quantization (`bitsandbytes`).
3. **Fine-Tuning vs. RAG for Factual Knowledge:** Although the LoRA model accurately learned our 36 store policies and generalized well to unseen composite questions, any future price change (e.g., SSD upgrade changing from `\$119` to `\$129`) would require re-running `SFTTrainer`. This observation directly demonstrates why LoRA is best suited for adapting **tone, formatting, and domain reasoning patterns**, whereas volatile factual catalogs are better served by **RAG** (explored in Lab 05).

---

## 5. Learning Outcomes

- **Parameter-Efficient Fine-Tuning (PEFT):** Learned the mathematical and practical mechanics of Low-Rank Adaptation (`LoraConfig`, rank `r`, scaling factor `lora_alpha`, target attention projections) and 4-bit NormalFloat (`nf4`) QLoRA quantization.
- **Instruction Dataset Curation:** Gained hands-on skill designing domain Q&A datasets and formatting multi-turn conversations with Hugging Face chat templates (`apply_chat_template`).
- **Supervised Fine-Tuning & Evaluation:** Mastered configuring and running `trl.SFTTrainer` and designing seen vs. unseen evaluation benchmarks to verify domain adaptation versus memorization.

---

## 6. Folder Structure & How to Run

```text
lab sheet 4/
├── screenshots/                            # Training loss chart, parameter plot & evaluation logs
│   ├── lora_training_and_parameter_efficiency.png
│   └── evaluation_comparison_outputs.txt
├── Lab sheet 4.pdf                         # Official PUSL3205 Lab Sheet 4 instructions PDF
├── PUSL3205_Lab4_LoRA_FineTuning.ipynb     # Main Jupyter Notebook implementing Tasks 1 to 8
├── README.md                               # Lab documentation
└── requirements.txt                        # Python package dependencies
```

```powershell
cd "lab sheet 4"
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook PUSL3205_Lab4_LoRA_FineTuning.ipynb
```
