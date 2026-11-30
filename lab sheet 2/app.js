const CATEGORIES = [
  { name: "Food", color: "#87A7D0" },
  { name: "Transport", color: "#5E89B8" },
  { name: "Coffee/Snacks", color: "#C18DB4" },
  { name: "Printing/Study", color: "#67B7D1" },
  { name: "Subscriptions", color: "#9C7BB8" }
];

const KEYWORD_RULES = [
  { category: "Coffee/Snacks", words: ["coffee", "latte", "espresso", "iced", "tea", "boba", "snack", "chips", "biscuit", "pastry", "cake", "donut", "soda", "juice"] },
  { category: "Transport", words: ["bus", "shuttle", "train", "uber", "pickme", "tuk", "taxi", "ride", "fare", "fuel", "petrol", "metro"] },
  { category: "Printing/Study", words: ["print", "printing", "photocopy", "copy", "bind", "binding", "notebook", "pen", "stationery", "lab", "book", "paper"] },
  { category: "Subscriptions", words: ["spotify", "netflix", "youtube", "icloud", "drive", "chatgpt", "canva", "notion", "sub", "subscription", "plan", "membership"] },
  { category: "Food", words: ["lunch", "dinner", "breakfast", "canteen", "meal", "rice", "kottu", "burger", "pizza", "sandwich", "food", "eat"] }
];

function createDefaultState() {
  return {
    allowance: 25000,
    daysLeft: 12,
    leakThreshold: 500,
    tipIndex: 0,
    expenses: [
      { id: 1, title: "Iced Caramel Coffee", amount: 380, category: "Coffee/Snacks", time: "Today, 9:15 AM" },
      { id: 2, title: "Campus Shuttle Bus", amount: 80, category: "Transport", time: "Today, 8:20 AM" },
      { id: 3, title: "Lab Report Printing", amount: 140, category: "Printing/Study", time: "Yesterday" },
      { id: 4, title: "Canteen Rice & Curry", amount: 450, category: "Food", time: "Yesterday" },
      { id: 5, title: "Evening Bubble Tea", amount: 420, category: "Coffee/Snacks", time: "Yesterday" },
      { id: 6, title: "Library Photocopies", amount: 110, category: "Printing/Study", time: "2 days ago" },
      { id: 7, title: "Afternoon Pastry & Tea", amount: 290, category: "Coffee/Snacks", time: "2 days ago" },
      { id: 8, title: "Main Canteen Lunch", amount: 480, category: "Food", time: "3 days ago" },
      { id: 9, title: "Hostel Snack Pack", amount: 340, category: "Coffee/Snacks", time: "3 days ago" },
      { id: 10, title: "Weekly Groceries", amount: 3200, category: "Food", time: "4 days ago" },
      { id: 11, title: "Textbook Rental", amount: 1800, category: "Printing/Study", time: "5 days ago" }
    ],
    subscriptions: [
      { id: 101, name: "Spotify Student", cost: 650, active: true },
      { id: 102, name: "Google One 100GB", cost: 550, active: true },
      { id: 103, name: "Canva Student Pro", cost: 900, active: true }
    ]
  };
}

let state = createDefaultState();

const elements = {
  daysLeftDisplay: document.getElementById("daysLeftDisplay"),
  gaugeProgress: document.getElementById("gaugeProgress"),
  dailySafeValue: document.getElementById("dailySafeValue"),
  dailySafeSub: document.getElementById("dailySafeSub"),
  allowanceValue: document.getElementById("allowanceValue"),
  totalSpentValue: document.getElementById("totalSpentValue"),
  remainingValue: document.getElementById("remainingValue"),
  paceIndicator: document.getElementById("paceIndicator"),
  spentPctLabel: document.getElementById("spentPctLabel"),
  coachMessage: document.getElementById("coachMessage"),
  coachActions: document.getElementById("coachActions"),
  coachTipCycleBtn: document.getElementById("coachTipCycleBtn"),
  smartLogForm: document.getElementById("smartLogForm"),
  smartLogInput: document.getElementById("smartLogInput"),
  quickChips: document.getElementById("quickChips"),
  expenseFeed: document.getElementById("expenseFeed"),
  feedCountLabel: document.getElementById("feedCountLabel"),
  leakAlertCard: document.getElementById("leakAlertCard"),
  leakStatusTitle: document.getElementById("leakStatusTitle"),
  leakStatusDesc: document.getElementById("leakStatusDesc"),
  leakPctBadge: document.getElementById("leakPctBadge"),
  leakMeterFill: document.getElementById("leakMeterFill"),
  analyticsTotalLabel: document.getElementById("analyticsTotalLabel"),
  stackedBar: document.getElementById("stackedBar"),
  categoryList: document.getElementById("categoryList"),
  microThresholdHint: document.getElementById("microThresholdHint"),
  leakItemsList: document.getElementById("leakItemsList"),
  allowanceInput: document.getElementById("allowanceInput"),
  allowanceRuleTag: document.getElementById("allowanceRuleTag"),
  daysLeftRange: document.getElementById("daysLeftRange"),
  daysRuleTag: document.getElementById("daysRuleTag"),
  leakThresholdRange: document.getElementById("leakThresholdRange"),
  thresholdRuleTag: document.getElementById("thresholdRuleTag"),
  subsList: document.getElementById("subsList"),
  subsTotalTag: document.getElementById("subsTotalTag"),
  addSubForm: document.getElementById("addSubForm"),
  newSubName: document.getElementById("newSubName"),
  newSubCost: document.getElementById("newSubCost"),
  resetDemoBtn: document.getElementById("resetDemoBtn"),
  toast: document.getElementById("toast"),
  navBtns: document.querySelectorAll(".nav-btn"),
  tabViews: document.querySelectorAll(".tab-view"),
  samplePills: document.querySelectorAll(".sample-pill")
};

let toastTimer = null;

function formatRs(amount) {
  const rounded = Math.round(amount);
  return `Rs. ${rounded.toLocaleString("en-US")}`;
}

function showToast(message) {
  elements.toast.textContent = message;
  elements.toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    elements.toast.classList.remove("show");
  }, 2400);
}

function classifyCategory(text) {
  const lower = text.toLowerCase();
  for (const rule of KEYWORD_RULES) {
    if (rule.words.some((word) => lower.includes(word))) {
      return rule.category;
    }
  }
  return "Food";
}

function cleanItemTitle(rawClause, amountStr) {
  const stripped = rawClause
    .replace(amountStr, "")
    .replace(/\b(spent|paid|bought|for|on|rs\.?|lkr|about|around|the|a|an|my)\b/gi, " ")
    .replace(/\s+/g, " ")
    .trim();

  if (!stripped) {
    return "Quick Expense";
  }

  return stripped
    .split(" ")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");
}

function parseSmartLog(inputText) {
  const clauses = inputText
    .split(/\s*(?:,|\+|&|\band\b|;)\s*/i)
    .map((part) => part.trim())
    .filter(Boolean);

  const parsedItems = [];

  for (const clause of clauses) {
    const match = clause.match(/(\d+(?:\.\d+)?)/);
    if (!match) continue;

    const amount = Math.round(parseFloat(match[1]));
    if (!amount || amount <= 0) continue;

    const title = cleanItemTitle(clause, match[0]);
    const category = classifyCategory(`${title} ${clause}`);

    parsedItems.push({
      title,
      amount,
      category
    });
  }

  return parsedItems;
}

function computeMetrics() {
  const activeSubsTotal = state.subscriptions
    .filter((sub) => sub.active)
    .reduce((sum, sub) => sum + sub.cost, 0);

  const expenseTotal = state.expenses.reduce((sum, item) => sum + item.amount, 0);
  const totalSpent = expenseTotal + activeSubsTotal;
  const remaining = Math.max(0, state.allowance - totalSpent);
  const overBudget = totalSpent > state.allowance;
  const dailySafe = remaining / Math.max(1, state.daysLeft);
  const spentPct = state.allowance > 0 ? Math.min(100, Math.round((totalSpent / state.allowance) * 100)) : 100;

  const categoryTotals = {};
  CATEGORIES.forEach((cat) => {
    categoryTotals[cat.name] = 0;
  });

  state.expenses.forEach((item) => {
    if (categoryTotals[item.category] !== undefined) {
      categoryTotals[item.category] += item.amount;
    } else {
      categoryTotals["Food"] += item.amount;
    }
  });

  categoryTotals["Subscriptions"] += activeSubsTotal;

  const microLeaks = state.expenses.filter((item) => item.amount <= state.leakThreshold);
  const microLeakTotal = microLeaks.reduce((sum, item) => sum + item.amount, 0);
  const microLeakPct = totalSpent > 0 ? Math.round((microLeakTotal / totalSpent) * 100) : 0;
  const isLeaking = microLeakPct > 20;

  return {
    activeSubsTotal,
    totalSpent,
    remaining,
    overBudget,
    dailySafe,
    spentPct,
    categoryTotals,
    microLeaks,
    microLeakTotal,
    microLeakPct,
    isLeaking
  };
}

function buildCoachInsights(metrics) {
  const insights = [];
  const coffeeSpend = metrics.categoryTotals["Coffee/Snacks"] || 0;
  const coffeePct = metrics.totalSpent > 0 ? Math.round((coffeeSpend / metrics.totalSpent) * 100) : 0;

  if (metrics.overBudget) {
    insights.push({
      text: `Alert: You have exceeded your ${formatRs(state.allowance)} allowance by ${formatRs(metrics.totalSpent - state.allowance)}. Pause non-essential subscriptions or cut micro-spends immediately.`,
      actions: [
        { label: "Review Subscriptions", view: "rules" },
        { label: "Inspect Leaks", view: "analytics" }
      ]
    });
  }

  if (metrics.isLeaking) {
    insights.push({
      text: `Invisible Leak Detected: ${metrics.microLeaks.length} small purchases under ${formatRs(state.leakThreshold)} total ${formatRs(metrics.microLeakTotal)} (${metrics.microLeakPct}% of spend). Skipping 1 daily snack saves ${formatRs(350 * state.daysLeft)} by month-end.`,
      actions: [
        { label: "View Leak Breakdown", view: "analytics" }
      ]
    });
  }

  if (coffeeSpend > 0 && coffeePct >= 15) {
    insights.push({
      text: `Coffee & Snacks hit ${formatRs(coffeeSpend)} (${coffeePct}% of total spend). Switching to campus thermos coffee 3 days a week keeps your daily safe limit above ${formatRs(metrics.dailySafe)}.`,
      actions: [
        { label: "Adjust Leak Threshold", view: "rules" }
      ]
    });
  }

  if (metrics.activeSubsTotal > state.allowance * 0.08) {
    insights.push({
      text: `Active subscriptions take ${formatRs(metrics.activeSubsTotal)}/mo. Pausing one unused plan boosts your Daily Safe-to-Spend by ${formatRs(650 / Math.max(1, state.daysLeft))}/day.`,
      actions: [
        { label: "Manage Subscriptions", view: "rules" }
      ]
    });
  }

  insights.push({
    text: `You have ${formatRs(metrics.remaining)} left for ${state.daysLeft} days. Keep daily spending under ${formatRs(metrics.dailySafe)} to finish the month debt-free.`,
    actions: [
      { label: "See Category Pace", view: "analytics" }
    ]
  });

  return insights;
}

function renderGauge(metrics) {
  const circumference = 2 * Math.PI * 64;
  const remainingRatio = state.allowance > 0 ? Math.max(0, Math.min(1, metrics.remaining / state.allowance)) : 0;
  const offset = circumference * (1 - remainingRatio);

  elements.gaugeProgress.style.strokeDasharray = `${circumference}`;
  elements.gaugeProgress.style.strokeDashoffset = `${offset}`;
  elements.gaugeProgress.classList.toggle("warning", remainingRatio < 0.25 || metrics.overBudget);

  elements.daysLeftDisplay.textContent = state.daysLeft;
  elements.dailySafeValue.textContent = formatRs(metrics.dailySafe);
  elements.dailySafeSub.textContent = metrics.overBudget ? "over budget" : "/ day";
  elements.allowanceValue.textContent = formatRs(state.allowance);
  elements.totalSpentValue.textContent = formatRs(metrics.totalSpent);
  elements.remainingValue.textContent = formatRs(metrics.remaining);
  elements.spentPctLabel.textContent = `${metrics.spentPct}% used`;

  if (metrics.overBudget) {
    elements.paceIndicator.textContent = "Allowance exceeded";
    elements.paceIndicator.classList.add("alert");
  } else if (metrics.dailySafe < 400) {
    elements.paceIndicator.textContent = "Tight pace — watch micro-spends";
    elements.paceIndicator.classList.add("alert");
  } else {
    elements.paceIndicator.textContent = "On track for month-end";
    elements.paceIndicator.classList.remove("alert");
  }
}

function renderCoach(metrics) {
  const insights = buildCoachInsights(metrics);
  const current = insights[state.tipIndex % insights.length];
  elements.coachMessage.textContent = current.text;
  elements.coachActions.innerHTML = "";

  current.actions.forEach((act) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "coach-action-btn";
    btn.textContent = act.label;
    btn.addEventListener("click", () => switchTab(act.view));
    elements.coachActions.appendChild(btn);
  });
}

function renderFeed() {
  elements.feedCountLabel.textContent = `${state.expenses.length} items`;
  elements.expenseFeed.innerHTML = "";

  if (state.expenses.length === 0) {
    elements.expenseFeed.innerHTML = `<li class="empty-state">No expenses logged yet. Tap a chip or type above.</li>`;
    return;
  }

  state.expenses.forEach((item) => {
    const isMicroLeak = item.amount <= state.leakThreshold;
    const li = document.createElement("li");
    li.className = "feed-item";
    li.innerHTML = `
      <div class="feed-left">
        <span class="feed-title">${escapeHtml(item.title)}</span>
        <div class="feed-meta">
          <span class="cat-tag">${escapeHtml(item.category)}</span>
          ${isMicroLeak ? `<span class="leak-tag">Micro-Leak</span>` : ""}
          <span>${escapeHtml(item.time)}</span>
        </div>
      </div>
      <div class="feed-right">
        <span class="feed-amount">${formatRs(item.amount)}</span>
        <button type="button" class="delete-item-btn" data-id="${item.id}" aria-label="Delete ${escapeHtml(item.title)}">&times;</button>
      </div>
    `;
    elements.expenseFeed.appendChild(li);
  });
}

function renderAnalytics(metrics) {
  elements.leakPctBadge.textContent = `${metrics.microLeakPct}%`;
  elements.leakMeterFill.style.width = `${Math.min(100, metrics.microLeakPct)}%`;
  elements.leakAlertCard.classList.toggle("is-leaking", metrics.isLeaking);

  if (metrics.isLeaking) {
    elements.leakStatusTitle.textContent = "Micro-Spend Leak Alert (>20%)";
    elements.leakStatusDesc.textContent = `${metrics.microLeaks.length} small purchases under ${formatRs(state.leakThreshold)} add up to ${formatRs(metrics.microLeakTotal)}, draining ${metrics.microLeakPct}% of your total spend.`;
  } else {
    elements.leakStatusTitle.textContent = "Micro-Spends Under Control";
    elements.leakStatusDesc.textContent = `Purchases under ${formatRs(state.leakThreshold)} currently account for ${metrics.microLeakPct}% of spending, safely below the 20% leak threshold.`;
  }

  elements.analyticsTotalLabel.textContent = `${formatRs(metrics.totalSpent)} total`;
  elements.stackedBar.innerHTML = "";
  elements.categoryList.innerHTML = "";

  CATEGORIES.forEach((cat) => {
    const val = metrics.categoryTotals[cat.name] || 0;
    const pct = metrics.totalSpent > 0 ? Math.round((val / metrics.totalSpent) * 100) : 0;

    if (pct > 0) {
      const seg = document.createElement("div");
      seg.className = "stacked-segment";
      seg.style.width = `${pct}%`;
      seg.style.background = cat.color;
      seg.title = `${cat.name}: ${formatRs(val)} (${pct}%)`;
      elements.stackedBar.appendChild(seg);
    }

    const row = document.createElement("div");
    row.className = "cat-row";
    row.innerHTML = `
      <div class="cat-row-top">
        <span class="cat-name-wrap">
          <span class="cat-swatch" style="background:${cat.color}"></span>
          ${cat.name}
        </span>
        <span class="cat-amounts"><strong>${formatRs(val)}</strong> (${pct}%)</span>
      </div>
      <div class="cat-bar-track">
        <div class="cat-bar-fill" style="width:${pct}%; background:${cat.color}"></div>
      </div>
    `;
    elements.categoryList.appendChild(row);
  });

  elements.microThresholdHint.textContent = `Under ${formatRs(state.leakThreshold)}`;
  elements.leakItemsList.innerHTML = "";

  if (metrics.microLeaks.length === 0) {
    elements.leakItemsList.innerHTML = `<li class="empty-state">No micro-expenses under ${formatRs(state.leakThreshold)}.</li>`;
  } else {
    metrics.microLeaks.forEach((item) => {
      const li = document.createElement("li");
      li.className = "feed-item";
      li.innerHTML = `
        <div class="feed-left">
          <span class="feed-title">${escapeHtml(item.title)}</span>
          <div class="feed-meta">
            <span class="cat-tag">${escapeHtml(item.category)}</span>
            <span>${escapeHtml(item.time)}</span>
          </div>
        </div>
        <div class="feed-right">
          <span class="feed-amount">${formatRs(item.amount)}</span>
        </div>
      `;
      elements.leakItemsList.appendChild(li);
    });
  }
}

function renderRules(metrics) {
  elements.allowanceInput.value = state.allowance;
  elements.allowanceRuleTag.textContent = formatRs(state.allowance);
  elements.daysLeftRange.value = state.daysLeft;
  elements.daysRuleTag.textContent = `${state.daysLeft} days`;
  elements.leakThresholdRange.value = state.leakThreshold;
  elements.thresholdRuleTag.textContent = formatRs(state.leakThreshold);
  elements.subsTotalTag.textContent = `${formatRs(metrics.activeSubsTotal)} / mo`;

  elements.subsList.innerHTML = "";
  state.subscriptions.forEach((sub) => {
    const li = document.createElement("li");
    li.className = "sub-item";
    li.innerHTML = `
      <div class="sub-info">
        <span class="sub-name">${escapeHtml(sub.name)}</span>
        <span class="sub-cost">${formatRs(sub.cost)} / month</span>
      </div>
      <button type="button" class="sub-toggle ${sub.active ? "" : "paused"}" data-sub-id="${sub.id}">
        ${sub.active ? "Active" : "Paused"}
      </button>
    `;
    elements.subsList.appendChild(li);
  });
}

function renderAll() {
  const metrics = computeMetrics();
  renderGauge(metrics);
  renderCoach(metrics);
  renderFeed();
  renderAnalytics(metrics);
  renderRules(metrics);
}

function addExpense(title, amount, category) {
  state.expenses.unshift({
    id: Date.now() + Math.floor(Math.random() * 1000),
    title,
    amount: Math.round(amount),
    category,
    time: "Just now"
  });
  state.tipIndex = 0;
  renderAll();
}

function switchTab(targetName) {
  elements.navBtns.forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.target === targetName);
  });
  elements.tabViews.forEach((view) => {
    view.classList.toggle("active", view.dataset.view === targetName);
  });
  document.getElementById("appViewport").scrollTo({ top: 0, behavior: "smooth" });
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

elements.smartLogForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const raw = elements.smartLogInput.value.trim();
  if (!raw) return;

  const parsed = parseSmartLog(raw);
  if (parsed.length === 0) {
    showToast("Include an amount, e.g. '350 iced coffee'");
    return;
  }

  parsed.reverse().forEach((item) => {
    addExpense(item.title, item.amount, item.category);
  });

  elements.smartLogInput.value = "";
  const summary = parsed.map((p) => `${p.title} (${formatRs(p.amount)})`).join(" + ");
  showToast(`AI Logged: ${summary}`);
});

elements.samplePills.forEach((pill) => {
  pill.addEventListener("click", () => {
    elements.smartLogInput.value = pill.dataset.prompt;
    elements.smartLogInput.focus();
  });
});

elements.quickChips.addEventListener("click", (event) => {
  const chip = event.target.closest(".chip-btn");
  if (!chip) return;
  const name = chip.dataset.name;
  const amount = Number(chip.dataset.amount);
  const category = chip.dataset.category;
  addExpense(name, amount, category);
  showToast(`Logged ${name} (${formatRs(amount)})`);
});

elements.expenseFeed.addEventListener("click", (event) => {
  const btn = event.target.closest(".delete-item-btn");
  if (!btn) return;
  const id = Number(btn.dataset.id);
  state.expenses = state.expenses.filter((item) => item.id !== id);
  renderAll();
  showToast("Expense removed");
});

elements.coachTipCycleBtn.addEventListener("click", () => {
  state.tipIndex += 1;
  renderCoach(computeMetrics());
});

elements.navBtns.forEach((btn) => {
  btn.addEventListener("click", () => switchTab(btn.dataset.target));
});

elements.allowanceInput.addEventListener("input", () => {
  const val = Number(elements.allowanceInput.value);
  if (val >= 500) {
    state.allowance = val;
    renderAll();
  }
});

elements.daysLeftRange.addEventListener("input", () => {
  state.daysLeft = Number(elements.daysLeftRange.value);
  renderAll();
});

elements.leakThresholdRange.addEventListener("input", () => {
  state.leakThreshold = Number(elements.leakThresholdRange.value);
  renderAll();
});

elements.subsList.addEventListener("click", (event) => {
  const btn = event.target.closest(".sub-toggle");
  if (!btn) return;
  const subId = Number(btn.dataset.subId);
  const target = state.subscriptions.find((s) => s.id === subId);
  if (!target) return;
  target.active = !target.active;
  renderAll();
  showToast(`${target.name} ${target.active ? "resumed" : "paused"}`);
});

elements.addSubForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const name = elements.newSubName.value.trim();
  const cost = Number(elements.newSubCost.value);
  if (!name || !cost || cost <= 0) return;

  state.subscriptions.push({
    id: Date.now(),
    name,
    cost: Math.round(cost),
    active: true
  });
  elements.newSubName.value = "";
  elements.newSubCost.value = "";
  renderAll();
  showToast(`Added ${name} (${formatRs(cost)}/mo)`);
});

elements.resetDemoBtn.addEventListener("click", () => {
  state = createDefaultState();
  renderAll();
  showToast("Demo data restored");
});

renderAll();
