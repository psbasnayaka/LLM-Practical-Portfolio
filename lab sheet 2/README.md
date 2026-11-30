# Lab Sheet 2 – AI in Everyday Challenges (Group 8: PocketPulse AI)

**Laboratory Session:** Lab 02 – LLMs in Everyday Life / AI in Everyday Challenges  
**Module:** PUSL3205 – Large Language Models and Generative AI  
**Assigned Group Scenario:** Group 8 – *The Budget-Challenged Student*  
**Summary:** Used an LLM as a product-development partner to conceptualize, design, and build **PocketPulse AI**, an interactive student micro-expense tracker and financial coach.

---

## 1. Objective

The purpose of this practical activity is to apply Large Language Models (LLMs) as a collaborative product-development partner to solve a real-world everyday challenge faced by university students. Focusing on **Group 8 – The Budget-Challenged Student**, our objective was to analyze why student allowances disappear within two weeks without any single large purchase, define a clear product concept, name, target user, and feature set, and build a functional visual prototype (`PocketPulse AI`) that detects hidden micro-spending leaks.

| Lab Sheet Requirement | Mapped File(s) in This Folder | Description |
| :--- | :--- | :--- |
| **Lab Brief & Group Challenge** | [`Lab sheet 2.pdf`](./Lab%20sheet%202.pdf) | Problem statement for Group 8 (*The Budget-Challenged Student*) requiring a product concept, name, key features, target user, and visual prototype. |
| **Group Activity Documentation** | [`group-activity/group-members.md`](./group-activity/group-members.md), [`group-activity/activity-outcomes.md`](./group-activity/activity-outcomes.md), [`group-activity/discussion-summary.md`](./group-activity/discussion-summary.md) | Group roles, 5 structured deliverable outcomes, and co-design discussion summary. |
| **Product Concept, Name & Target User** | [`index.html`](./index.html), [`README.md`](./README.md) | **PocketPulse AI — Student Micro-Expense Coach**, designed for university students managing a fixed monthly allowance across daily campus expenses. |
| **Key Features & AI Logic** | [`app.js`](./app.js) | Natural language expense parser, Daily Safe-to-Spend engine, Invisible Leak Detector (`>20%` threshold), AI Spending Coach, and Subscription Manager. |
| **Visual Prototype & Evidence** | [`index.html`](./index.html), [`styles.css`](./styles.css), [`screenshots/`](./screenshots/) | Interactive 3-tab mobile application UI (`410x830px`) with analytics chart and verification outputs. |

---

## 2. Tasks and Implementation

### Step 1: Defined the Product Concept, Name, and Target User (Group 8)
- Partnered with an LLM through iterative prompt engineering to analyze the Group 8 challenge where daily student micro-expenses (food, transport, coffee, printing, subscriptions) quietly drain monthly budgets.
- Defined **PocketPulse AI** (*Student Micro-Spend Coach*) for university students living on a fixed monthly allowance (`Rs. 25,000` default with `12 days` remaining in the budget cycle).
- Established the core value proposition: give students a single live **"Daily Safe-to-Spend"** number (`Remaining Balance ÷ Days Remaining`) and automatically flag **"Invisible Micro-Leaks"** (purchases under `Rs. 500`).

### Step 2: Built the Interactive Mobile Visual Prototype ([`index.html`](./index.html) & [`styles.css`](./styles.css))
- Created a 3-tab mobile application mock-up rendered inside a desktop phone stage (`AI Active` status bar, scrollable viewport, bottom navigation bar):
  - **Tab 1 – Dashboard (`#view-dashboard`):** Animated SVG circular gauge, AI Spending Coach card, AI Smart Log natural language input bar, 1-Tap Micro-Expense chips (`Coffee Rs. 350`, `Bus Rs. 80`, `Printing Rs. 120`, `Lunch Rs. 450`, `Sub Rs. 600`), and Live Expense Feed.
  - **Tab 2 – Analytics & Leaks (`#view-analytics`):** Invisible Leak Detector card with a `20%` alert marker, multi-segment stacked category distribution bar, per-category progress bars, and filtered Detected Micro-Leaks list.
  - **Tab 3 – Rules & Subs (`#view-rules`):** Live sliders/inputs for Monthly Allowance (`Rs. 1,000+`), Days Remaining (`1–30 days`), Micro-Leak Threshold (`Rs. 150–1,000`), Active Subscriptions toggle list, and Reset Demo Data control.

### Step 3: Implemented Natural Language Expense Parsing & Auto-Categorization ([`app.js`](./app.js))
- Implemented `parseSmartLog()`, `cleanItemTitle()`, and `classifyCategory()` in [`app.js`](./app.js) so students can log multiple expenses in a single casual phrase.
- Splits compound inputs by `,`, `+`, `&`, `and`, or `;`, extracts numeric amounts via regex `/(\d+(?:\.\d+)?)/`, and matches item text against campus-specific keyword rules (`coffee/boba` -> `Coffee/Snacks`, `bus/shuttle/pickme/tuk` -> `Transport`, `print/photocopy/lab` -> `Printing/Study`, `canteen/rice/kottu` -> `Food`, `spotify/canva/icloud` -> `Subscriptions`).

### Step 4: Implemented the Micro-Leak Detector & AI Spending Coach ([`app.js`](./app.js))
- Built `computeMetrics()` and `buildCoachInsights()` in [`app.js`](./app.js) to evaluate the preloaded student dataset (11 expenses + 3 active subscriptions) and generate real-time coaching tips whenever micro-purchases under `Rs. 500` exceed `20%` of total expenditure.

---

## 3. Results and Evidence

- **Visual Analytics & Verification Log:** See [`screenshots/pocketpulse_analytics_overview.png`](./screenshots/pocketpulse_analytics_overview.png) and [`screenshots/prototype_verification_output.txt`](./screenshots/prototype_verification_output.txt).
- **Natural Language Smart Log Output:**
  - Entering `"spent 350 on iced coffee and 120 on printing"` automatically parses and logs two separate items: **`Iced Coffee (Rs. 350)`** under `Coffee/Snacks` + **`Printing (Rs. 120)`** under `Printing/Study`, displaying the toast notification: `AI Logged: Iced Coffee (Rs. 350) + Printing (Rs. 120)`.
- **Quantitative Budget & Micro-Leak Evaluation (Default Dataset: `Rs. 25,000` Allowance, `12 Days` Left):**
  - **Total Spent:** `Rs. 9,790` (`Rs. 7,690` across 11 expenses + `Rs. 2,100` across 3 subscriptions = `39% used`).
  - **Remaining Balance:** `Rs. 15,210` | **Daily Safe-to-Spend:** **`Rs. 1,268 / day`** (`On track for month-end`).
  - **Category Breakdown:** `Food`: `Rs. 4,130` (`42%`), `Subscriptions`: `Rs. 2,100` (`21%`), `Printing/Study`: `Rs. 2,050` (`21%`), `Coffee/Snacks`: `Rs. 1,430` (`15%`), `Transport`: `Rs. 80` (`1%`).
  - **Invisible Leak Detection Result:** Flagged **9 micro-purchases** under `Rs. 500` totaling **`Rs. 2,690` (`27%` of total spend)**, triggering `"Micro-Spend Leak Alert (>20%)"` and the AI Coach insight:
    > *"Invisible Leak Detected: 9 small purchases under Rs. 500 total Rs. 2,690 (27% of spend). Skipping 1 daily snack saves Rs. 4,200 by month-end."*

---

## 4. Observations

1. **Eliminating Logging Friction is Critical for Student Adoption:** During our group analysis, we observed that traditional budgeting apps fail because students will not fill out multi-field forms for a `Rs. 80` bus ticket or `Rs. 140` lab printout. Combining 1-tap quick chips with a single-line natural language parser reduced expense entry time to under 3 seconds.
2. **Cumulative Impact of Micro-Transactions:** Even when total spending (`Rs. 9,790` out of `Rs. 25,000`) appears healthy on a macro level, `27%` of that outflow consisted of sub-`Rs. 500` purchases. Highlighting this specific ratio (`>20%` leak threshold) provided much clearer behavioral feedback than standard category pie charts.
3. **Human Filtering of LLM Co-Design Suggestions:** While the LLM rapidly generated feature ideas and UI copy, its initial suggestions included overly complex features (such as automated stock micro-investing and tax categorization) that did not fit allowance-dependent students. Human domain judgment was necessary to keep the prototype focused on campus expenses.

---

## 5. Learning Outcomes

- **LLM-Assisted Product Ideation & Co-Design:** Learned how to structure iterative prompts to decompose a user persona challenge into value propositions, behavioral metrics, and actionable product features.
- **Natural Language Parsing for Frictionless UX:** Gained practical experience implementing compound sentence splitting, regex numeric extraction, and domain-specific keyword classification in JavaScript.
- **Rapid Interactive Prototyping:** Developed a self-contained, responsive mobile web prototype (`HTML5`, `CSS3`, `JavaScript`) demonstrating real-time AI coaching and visual data storytelling.

---

## 6. Folder Structure & How to Run

```text
lab sheet 2/
├── group-activity/                           # Group 8 activity documentation
│   ├── group-members.md                      # Team roles and contributions
│   ├── activity-outcomes.md                  # 5 structured deliverable outcomes
│   └── discussion-summary.md                 # Summary of group analysis & LLM co-design
├── screenshots/                              # Visual evidence and verification logs
│   ├── pocketpulse_analytics_overview.png    # Category breakdown & micro-leak chart
│   └── prototype_verification_output.txt     # Verification log of NLP parser & metrics
├── Lab sheet 2.pdf                           # Official PUSL3205 Lab Sheet 2 PDF
├── index.html                                # Main HTML5 structure for PocketPulse AI
├── styles.css                                # Dark-mode mobile frame and gauge styling
├── app.js                                    # NLP expense parser, leak detector, and UI logic
└── README.md                                 # Lab documentation
```

```powershell
cd "lab sheet 2"
Start-Process "index.html"
```
