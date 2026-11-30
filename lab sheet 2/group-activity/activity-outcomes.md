# Lab 02 – Group Activity Outcomes

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Assigned Scenario:** Group 8 – *The Budget-Challenged Student*  
**Product Concept:** **PocketPulse AI** (*Student Micro-Expense Coach*)  

---

## 1. Required Activity Deliverables (From Lab Sheet 2 Brief)

During the Lab 02 group session, our group partnered with a Large Language Model to analyze the Group 8 problem statement and produce the five core outcomes required by the brief:

| # | Required Outcome | Group 8 Final Decision & Specification |
| :---: | :--- | :--- |
| **1** | **Product Concept** | An AI-powered mobile micro-expense tracker and behavioral financial coach tailored specifically for university students. Instead of complex accounting ledgers, it translates a student's remaining monthly allowance into a single real-time **"Daily Safe-to-Spend"** limit and automatically flags **"Invisible Micro-Leaks"** (frequent small purchases under `Rs. 500`). |
| **2** | **Product Name** | **PocketPulse AI** — *Student Micro-Spend Coach* |
| **3** | **Target User** | Undergraduate and postgraduate university students living on a fixed monthly allowance (e.g., `Rs. 25,000 / month`) who rapidly deplete their funds through unmonitored daily campus outflows (canteen meals, shuttle buses, tuk-tuks, iced coffee, lab printing, and digital student subscriptions). |
| **4** | **Key Features** | 1. **Natural Language Smart Expense Log:** Type compound sentences like `"spent 350 on iced coffee and 120 on printing"` to log and categorize multiple items at once.<br>2. **Live Daily Safe-to-Spend Gauge:** Dynamically recalculates `(Remaining Balance ÷ Days Remaining)` after every transaction.<br>3. **Invisible Micro-Leak Detector:** Automatically isolates transactions under `Rs. 500` and triggers a warning when micro-spends exceed `20%` of total expenditure.<br>4. **Proactive AI Spending Coach:** Generates actionable monthly savings projections (e.g., how much skipping one daily snack saves by month-end).<br>5. **Student Subscription Audit:** Tracks recurring monthly deductions (`Spotify Student`, `Google One`, `Canva Pro`) alongside daily cash spends. |
| **5** | **Visual Prototype / Mock-up** | Built an interactive, zero-dependency 3-tab mobile application prototype ([`../index.html`](../index.html), [`../styles.css`](../styles.css), [`../app.js`](../app.js)) featuring **Dashboard**, **Analytics & Leaks**, and **Rules & Subs** views. |

---

## 2. Quantitative Prototype Verification Results

Using our default university student test profile (`Rs. 25,000` monthly allowance, `12 days` remaining in the month, and `Rs. 500` micro-leak threshold):

- **Total Logged Spend:** `Rs. 9,790` (`Rs. 7,690` across 11 campus expenses + `Rs. 2,100` across 3 active student subscriptions = **39% of allowance used**).
- **Remaining Allowance:** `Rs. 15,210`
- **Computed Daily Safe-to-Spend:** **`Rs. 1,268 / day`** (`15,210 / 12 days` — Status: *On track for month-end*).
- **Micro-Leak Detection Output:** Identified **9 micro-transactions under `Rs. 500`** totaling **`Rs. 2,690` (`27%` of total spend)**, exceeding the `20%` alert threshold and generating the coaching intervention:
  > *"Invisible Leak Detected: 9 small purchases under Rs. 500 total Rs. 2,690 (27% of spend). Skipping 1 daily snack saves Rs. 4,200 by month-end."*
