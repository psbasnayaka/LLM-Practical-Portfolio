# Lab Sheet 1 – Sentiment Analysis Using Traditional Machine Learning

**Laboratory Session:** Lab 01 – Sentiment Analysis Using Traditional Machine Learning  
**Module:** PUSL3205 – Large Language Models and Generative AI  
**Summary:** End-to-end sentiment classification on the UCI Sentiment Labelled Sentences dataset using text preprocessing, Bag-of-Words (BOW), TF-IDF, Logistic Regression, and Support Vector Machines (SVM).

---

## 1. Objective

The purpose of this practical activity is to build a foundational traditional Machine Learning NLP pipeline before moving to neural Large Language Models. We load and clean raw review sentences from Amazon, IMDb, and Yelp, explore word frequency distributions across sentiment classes, convert text into numerical feature vectors (Bag-of-Words and TF-IDF), train binary sentiment classifiers (Logistic Regression and Linear Support Vector Machines), and evaluate their performance and structural limitations on unseen sentences.

| Lab Sheet Requirement | File in This Folder |
| :--- | :--- |
| **Task 1:** Download and load the UCI Sentiment Labelled Sentences dataset | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb), [`data/sentiment_labelled_sentences.zip`](./data/sentiment_labelled_sentences.zip) |
| **Task 2:** Perform basic text preprocessing (lowercase, remove punctuation/numbers, strip extra whitespace, create `clean_text`, compare original vs. cleaned) | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb) |
| **Task 3:** Explore the text data (positive/negative examples, top frequent words, vocabulary differences) | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb), [`screenshots/cell_08_plot_01.png`](./screenshots/cell_08_plot_01.png) |
| **Task 4:** Split the dataset into training and testing sets | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb) |
| **Task 5:** Create Bag-of-Words (BOW) and TF-IDF feature representations | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb) |
| **Task 6:** Train Machine Learning models (Logistic Regression & SVM) | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb) |
| **Task 7:** Evaluate model performance (Accuracy, Precision, Recall, F1-Score, Confusion Matrix) | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb), [`screenshots/cell_17_plot_02.png`](./screenshots/cell_17_plot_02.png) |
| **Task 8:** Test the trained models with new custom sentences | [`PUSL3205_Lab1_Sentiment_Analysis.ipynb`](./PUSL3205_Lab1_Sentiment_Analysis.ipynb), [`screenshots/execution_outputs.txt`](./screenshots/execution_outputs.txt) |
| **Dependencies:** Required Python packages (`pandas`, `numpy`, `nltk`, `scikit-learn`, `matplotlib`, `seaborn`, `jupyter`) | [`requirements.txt`](./requirements.txt) |

---

## 2. Tasks and Implementation

### Step 1: Downloaded and Loaded the Dataset
- Programmatically downloaded the UCI **Sentiment Labelled Sentences** archive (`sentiment_labelled_sentences.zip`) into [`data/`](./data/) and extracted the three tab-separated source files: `amazon_cells_labelled.txt`, `imdb_labelled.txt`, and `yelp_labelled.txt`.
- Loaded each file with `pd.read_csv(..., sep="\t", quoting=3)` and combined them into a single DataFrame (`3,000 rows × 3 columns`).

### Step 2: Performed Basic Text Preprocessing
- Implemented `preprocess_text()` to convert sentences to lowercase, strip numbers/punctuation/special characters via regex (`re.sub(r"[^a-z\s]", " ", text)`), and collapse extra whitespace (`re.sub(r"\s+", " ", text).strip()`).
- Stored the output in a new `clean_text` column and displayed a 10-row side-by-side comparison table (e.g., `"Avoid at ALL costs!"` -> `"avoid at all costs"`).

### Step 3: Explored the Text Data
- Displayed 5 positive (`label = 1`) and 5 negative (`label = 0`) review samples.
- Removed NLTK English stopwords and single-character tokens, then plotted side-by-side horizontal bar charts of the top 15 most frequent words overall, in positive reviews, and in negative reviews.

### Step 4: Split the Dataset
- Used Scikit-learn's `train_test_split(X, y, test_size=0.20, stratify=y, random_state=42)` on `clean_text` (`X`) and `label` (`y`), yielding **2,400 training samples** and **600 testing samples** with an exact 50/50 class balance.

### Step 5: Created BOW and TF-IDF Feature Representations
- Fitted `CountVectorizer()` (Bag-of-Words) and `TfidfVectorizer()` (TF-IDF bonus comparison) strictly on `X_train`, then transformed both `X_train` and `X_test` to prevent data leakage.
- Learned vocabulary size of **4,479 unique tokens**, producing sparse matrices of shape `(2400, 4479)` for training and `(600, 4479)` for testing.

### Step 6: Trained Machine Learning Models
- Trained three classifiers on the extracted training features:
  1. **Logistic Regression (BOW):** `LogisticRegression(max_iter=1000, random_state=42)`
  2. **Support Vector Machine (BOW):** `LinearSVC(random_state=42)`
  3. **Logistic Regression (TF-IDF):** `LogisticRegression(max_iter=1000, random_state=42)`

---

## 3. Results and Evidence

- **Dataset & Vocabulary Exploration Output ([`screenshots/cell_08_plot_01.png`](./screenshots/cell_08_plot_01.png)):**
  - **Shared domain words in both top-15 lists:** `film`, `food`, `good`, `like`, `movie`, `one`, `phone`, `place`, `really`, `service`.
  - **Top words exclusive to Positive Top-15:** `great` (201), `well` (68), `best` (63), `love` (56), `excellent` (52).
  - **Top words exclusive to Negative Top-15:** `bad` (100), `time` (62), `would` (59), `even` (48), `back` (48).

- **Classifier Performance on 600 Held-Out Test Sentences ([`screenshots/cell_17_plot_02.png`](./screenshots/cell_17_plot_02.png)):**

| Model | Accuracy | Precision (Macro) | Recall (Macro) | F1-Score (Macro) | F1-Score (Positive) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression (BOW)** | **82.17%** (`0.8217`) | `0.8227` | `0.8217` | `0.8215` | `0.8266` |
| **LinearSVC / SVM (BOW)** | **81.00%** (`0.8100`) | `0.8127` | `0.8100` | `0.8096` | `0.8185` |
| **Logistic Regression (TF-IDF)** | **83.33%** (`0.8333`) | `0.8351` | `0.8333` | `0.8331` | `0.8392` |

- **Custom Sentence Evaluation ([`screenshots/execution_outputs.txt`](./screenshots/execution_outputs.txt)):**
  - **Clear Positive & Clear Negative (4 sentences):** All 3 models predicted **100% accurately**.
  - **Tricky / Mixed Sentiment (3 sentences):**
    - `"The cinematography was stunning, although the pacing felt a bit slow at first."` -> Correctly classified as `Positive`.
    - `"I wanted to love this restaurant because the decor is nice, but the food was cold and tasteless."` -> Misclassified as `Positive` due to high-weight positive tokens (`love`, `nice`).
    - `"Not bad at all, it actually works much better than I expected."` -> Misclassified as `Negative` because unigram vectorizers treat `"not"` and `"bad"` as independent tokens.

---

## 4. Observations

1. **TF-IDF Outperforms Raw Bag-of-Words:** Weighting terms by Inverse Document Frequency improved Logistic Regression accuracy from **82.17% (BOW)** to **83.33% (TF-IDF)** by down-weighting frequent domain nouns (`movie`, `phone`, `food`, `place`) that appear equally in both positive and negative reviews, while amplifying discriminative sentiment adjectives (`excellent`, `worst`, `terrible`).
2. **Negation & Contrast Blindness in Unigram Representations:** The primary challenge encountered was false classification on double-negation (*"Not bad at all"*) and contrastive clauses (*"...decor is nice, but the food was cold..."*). Because BOW and TF-IDF discard word order and syntax, they cannot model how `"not"` inverts `"bad"` or how a trailing `"but"` clause overrides earlier praise. This directly motivates context-aware Transformer self-attention covered in subsequent labs.
3. **Preventing Data Leakage:** A critical implementation detail was calling `.fit_transform()` exclusively on `X_train` and `.transform()` on `X_test`. Fitting the vectorizer on the full dataset prior to splitting leaks test vocabulary and document frequency statistics into training.

---

## 5. Learning Outcomes

- **Text Preprocessing & Exploratory NLP:** Gained practical skill in regex text normalization, stopword filtering, and class-conditional lexical frequency visualization.
- **Sparse Feature Engineering:** Learned how to transform variable-length text into fixed-dimensional Bag-of-Words (`CountVectorizer`) and TF-IDF (`TfidfVectorizer`) sparse matrices without data leakage.
- **Supervised Classification & Evaluation:** Mastered training linear discriminative classifiers (`LogisticRegression`, `LinearSVC`) and interpreting precision, recall, macro F1-scores, and confusion matrices.
- **Critical Awareness of Classical NLP Limits:** Empirically demonstrated why bag-of-unigrams models fail on compositional semantics, motivating positional encodings and self-attention in Large Language Models.

---

## 6. Folder Structure & How to Run

```text
lab sheet 1/
├── data/                                     # UCI Sentiment Labelled Sentences dataset
├── screenshots/                              # Exported plots & execution output logs
│   ├── cell_08_plot_01.png                   # Top-15 word frequency bar charts
│   ├── cell_17_plot_02.png                   # Side-by-side Confusion Matrices (BOW LR vs SVM)
│   └── execution_outputs.txt                 # Complete notebook execution log
├── Lab sheet 1.pdf                           # Official lab instructions PDF
├── PUSL3205_Lab1_Sentiment_Analysis.ipynb    # Completed Jupyter Notebook with code, charts, and outputs
├── README.md                                 # Lab documentation
└── requirements.txt                          # Python package dependencies
```

```powershell
cd "lab sheet 1"
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook PUSL3205_Lab1_Sentiment_Analysis.ipynb
```
