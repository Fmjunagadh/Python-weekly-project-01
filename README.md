# Weekly Project 01 — AI-Powered Daily Task Manager 🧠✅

A Python CLI app that helps you organize your daily tasks into **completed** and **incomplete** categories, powered by the **Anthropic Claude API**.

---

## 📌 Features

| Feature | Description |
|---|---|
| 📋 Create Checklist | Manually enter tasks or get AI-suggested tasks |
| 🌙 End-of-Day Review | Mark each task as done or not done |
| 🤖 AI Analysis | Claude gives a motivational daily summary |
| 💾 Save Report | Auto-saves a `.txt` report for the day |

---

## 🚀 How to Run

### 1. Clone / Download
```bash
git clone https://github.com/your-username/weekly-project-01.git
cd weekly-project-01
```

### 2. Install Dependencies
```bash
pip install anthropic
```

### 3. Set Your API Key
```bash
# macOS / Linux
export ANTHROPIC_API_KEY="your-key-here"

# Windows (CMD)
set ANTHROPIC_API_KEY=your-key-here

# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="your-key-here"
```

Get your free API key at: https://console.anthropic.com

### 4. Run the Program
```bash
python weekly_project_01_task_manager.py
```

---

## 🗂️ Project Structure

```
weekly-project-01/
│
├── weekly_project_01_task_manager.py   # Main program
├── README.md                           # This file
└── task_report_YYYY-MM-DD.txt          # Auto-generated daily reports
```

---

## 💡 How It Works

```
START OF DAY
    │
    ▼
Create Checklist  ──► Manual entry  OR  AI-suggested tasks (Claude)
    │
    ▼
    ... work through your day ...
    │
    ▼
END-OF-DAY REVIEW
    │
    ├──► Finished?  YES  ──► completed_tasks  ✅
    │
    └──► Finished?  NO   ──► incomplete_tasks ⏳
    │
    ▼
AI Analysis  ──► Claude gives personalized feedback
    │
    ▼
Save Report  ──► task_report_YYYY-MM-DD.txt  💾
```

---

## 📄 Sample Output

```
Daily Task Report — 2026-04-07
========================================
Tasks Planned : 5
Completed     : 3
Incomplete    : 2

COMPLETED TASKS:
  [x] Write project README
  [x] Set up virtual environment
  [x] Study Python functions

INCOMPLETE TASKS:
  [ ] Push code to GitHub
  [ ] Review assignment rubric

AI DAILY ANALYSIS:
You had a solid day completing 3 out of 5 tasks — great momentum!
Focus on the GitHub push tomorrow morning while your energy is fresh.
```

---

## 🛠️ Requirements

- Python 3.9+
- `anthropic` library (`pip install anthropic`)
- Anthropic API key

---

## 📚 Learning Goals (Weekly Project 01)

- [x] Working with **lists** (`completed_tasks`, `incomplete_tasks`)
- [x] Using **functions** to organize code
- [x] Taking **user input** and making decisions
- [x] **File I/O** — writing reports to `.txt` files
- [x] Integrating an **AI API** (Anthropic Claude)
- [x] **JSON parsing** from AI responses

---

*Built as part of Weekly Project 01 — Python using AI*
