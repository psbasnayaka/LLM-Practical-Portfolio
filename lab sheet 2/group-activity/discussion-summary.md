# Lab 02 – Group Discussion Summary & LLM Co-Design Reflection

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Assigned Scenario:** Group 8 – *The Budget-Challenged Student*  
**Product Name:** **PocketPulse AI**  

---

## 1. Why Traditional Budgeting Apps Fail University Students

Our group began by discussing why students rarely stick to existing budgeting tools (such as Excel spreadsheets or bank-linked personal finance apps). We identified three core friction points:
1. **High Logging Friction:** Students make 3–5 small cash or QR transactions per day (e.g., `Rs. 80` campus bus, `Rs. 140` lab printing, `Rs. 380` iced coffee). Opening a traditional app, selecting a category dropdown, entering the date, and typing the amount for a `Rs. 100` purchase takes too much effort, leading students to abandon logging within days.
2. **Cognitive Blindness to "Micro-Leaks":** Because no single transaction feels expensive (`< Rs. 500`), students do not perceive a threat to their budget until these small purchases cumulatively consume 25%–35% of their monthly allowance in two weeks.
3. **Static Category Budgets vs. Dynamic Daily Limits:** Knowing that `"Food is 62% spent"` does not immediately answer the student's real question at the canteen counter: *"How much can I safely spend today without running out of money before the 30th?"*

---

## 2. How We Used the LLM as a Product-Development Partner

Instead of asking the LLM for a generic budgeting app, we used iterative prompt engineering across four stages:

1. **Stage 1 – Problem Framing & Behavioural Analysis:**  
   We prompted the LLM with the Group 8 scenario and asked it to identify psychological triggers behind student overspending. This surfaced the concept of **"Invisible Micro-Leaks"** versus fixed academic/living costs.
2. **Stage 2 – Feature Prioritization & Constraint Setting:**  
   We constrained the design to **zero-friction mobile interactions** suitable for a Sri Lankan university context (`Rs.` currency, campus shuttle/tuk-tuk transport, printing/photocopy costs, canteen meals). We selected the **Daily Safe-to-Spend Gauge** as the primary metric and a **1-line Natural Language Smart Log** (`"spent 350 on iced coffee and 120 on printing"`) as the primary input method.
3. **Stage 3 – Algorithmic Rule Design:**  
   We worked with the LLM to formalize the leak detection rule: any non-essential transaction below a user-configurable threshold (default `Rs. 500`) is tagged as a micro-spend, and if cumulative micro-spends exceed **20% of total outlay**, the AI Coach switches from normal tracking to proactive savings interventions.
4. **Stage 4 – Rapid UI Prototyping:**  
   We translated the wireframes into a responsive 3-tab mobile application (`index.html`, `styles.css`, `app.js`) with an SVG circular allowance gauge, 1-tap quick chips, multi-item NLP parsing, and interactive sliders.

---

## 3. Key Takeaways from the Group Discussion

- **LLMs Excel at Reducing Input Friction:** Using natural language parsing to extract multiple items, amounts, and categories from a single casual phrase turns a 30-second data-entry chore into a 3-second text message.
- **Actionable Coaching Beats Raw Charts:** Students respond far better to concrete forward-looking translations (*"Skipping 1 daily snack saves Rs. 4,200 by month-end"*) than retrospective pie charts.
- **Human Judgment Remains Essential in Co-Design:** Initial LLM suggestions included complex features like stock-market micro-investing and credit-score tracking, which were unrealistic for allowance-dependent students. Filtering the LLM's ideas through real student lived experience was crucial to keeping **PocketPulse AI** focused and practical.
