# 🛠️ AI-Assisted Runbook Generator

> Turn live Linux system data into a ready-to-use incident runbook, written by a *local AI model*. No cloud API, no API keys.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/AI-Ollama-000000)
![Platform](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black)
![Status](https://img.shields.io/badge/Status-Learning%20Project-blue)

---

## 📖 About

When a server breaks at 3 AM, engineers need clear steps, fast. This project collects real facts about the machine (OS, CPU, memory, disk, failing services), asks a local LLM to write an incident runbook for a chosen scenario, and exports it as:

- 📄 *Markdown* for humans to read during an incident
- ⚙️ *YAML* for tools and automation to consume

Built as part of my *AIOps / DevOps* learning path at Al Nafi.

---

## 🔄 How It Works


┌────────────────────┐   ┌──────────────────┐   ┌─────────────────────┐
│ 1. Collect context │ → │ 2. Pick scenario │ → │ 3. Generate with AI │
│  (collect_context) │   │  (e.g. Disk full)│   │ (Ollama local model)│
└────────────────────┘   └──────────────────┘   └──────────┬──────────┘
                                                           ↓
                          ┌─────────────────┐   ┌─────────────────────┐
                          │ 5. Show summary │ ← │ 4. Export .md/.yaml │
                          └─────────────────┘   └─────────────────────┘


---

## 📁 Project Structure

| File | Role |
|------|------|
| generate_runbook.py | *Entry point.* Runs the 5-step workflow (main()) |
| collect_context.py | SystemContextCollector gathers host facts |
| runbook_generator.py | Runbook data container and RunbookGenerator (prompt, Ollama call, exports) |
| runbook_tempalte.md | Markdown template filled with $placeholders |
| output/ | Generated runbooks (.md and .yaml), created on first run |

---

## 🚀 Quick Start

### 1. Requirements
- Linux (Ubuntu recommended)
- Python 3.10+
- [Ollama](https://ollama.com) installed and running
- *4 GB+ RAM recommended* for the model
- Optional: pip install pyyaml for pretty YAML (falls back to JSON-style YAML without it)

### 2. Get a model
bash
ollama pull llama3.2:1b


### 3. Clone and run
bash
git clone https://github.com/<your-username>/ai-runbook-generator.git
cd ai-runbook-generator
OLLAMA_MODEL=llama3.2:1b python3 generate_runbook.py


Or pick the scenario directly:
bash
OLLAMA_MODEL=llama3.2:1b python3 generate_runbook.py 2


---

## 🎯 Incident Scenarios

| # | Scenario |
|---|----------|
| 1 | High CPU usage |
| 2 | Disk space full |
| 3 | Service down (nginx not responding) |
| 4 | Out of memory (OOM killer active) |

---

## ⚙️ Configuration

| Variable | Default | Purpose |
|----------|---------|---------|
| OLLAMA_URL | http://localhost:11434/api/generate | Ollama API endpoint |
| OLLAMA_MODEL | llama3.2 | Model name (must match ollama list) |

The context window size (num_ctx) is set in RunbookGenerator.__init__. Larger values use more RAM.

---

## 📄 Example Output

markdown
# Runbook: Disk space full

**Severity:** high
**Host:** my-server
**Generated:** 2026-11-27T08:25:43

## Summary
Root filesystem is running out of space...

## Diagnosis Steps
- df -h
- du -sh /var/log/*
...


(Add a screenshot of your real output here.)

---

## 🧠 What I Learned

- Python classes, __init__, self, and the if __name__ == "__main__" pattern
- @dataclass for clean data containers
- Calling a local LLM over HTTP with urllib
- Forcing structured JSON output from a model
- Filling files with string.Template
- Exporting the same data as Markdown and YAML

---

## 🩺 Troubleshooting

| Problem | Fix |
|---------|-----|
| HTTP Error 404 | Model name is wrong. Match it to ollama list |
| timed out / very slow | Not enough RAM. Use a smaller model, add swap, or a bigger machine |
| AttributeError: ... no attribute 'model' | Method must be __init__ (double underscores) |
| cannot import name ... partially initialized | File contents are mixed up. Library and script must be in separate files |

---

## 🗺️ Roadmap

- [ ] Offline mode (built-in templates, no AI needed)
- [ ] More scenarios (network down, failed deployment)
- [ ] Collect Docker and Kubernetes context
- [ ] Web UI

---

## 👤 Author

*Farhad Ali Zahid*
AI Operations student at Al Nafi · Linux · AWS · Cloud · DevOps

🔗 [LinkedIn](https://www.linkedin.com/in/farhad-ali-zahid-99a846446)

Learning in public on the way to AIOps and DevSecOps.

---

⭐ If this helped you, give the repo a star!
