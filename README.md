# CrewAI Research & Code Assistant 🔬

> **Multi-agent research and code assistant** powered by CrewAI. Agents collaborate to research topics, analyse data with DuckDB, and assist with code — all through a clean web interface.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![CrewAI](https://img.shields.io/badge/CrewAI-FF6B35?style=flat&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=flat&logo=duckdb&logoColor=black)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

---

## What It Does

A multi-agent system where specialized CrewAI agents collaborate:

- **Research Agent** — Gathers and synthesizes information on any topic
- **Code Agent** — Writes, reviews, and explains code
- **Analytics Agent** — Queries structured data via DuckDB and reports findings

All accessible through a lightweight Flask web UI.

---

## Agent Architecture

```
User Request
    │
    ▼
┌─────────────────────────┐
│     CrewAI Crew         │
│                         │
│  ┌──────────────────┐   │
│  │  Research Agent  │   │  ← Web search + synthesis
│  └──────────────────┘   │
│                         │
│  ┌──────────────────┐   │
│  │   Code Agent     │   │  ← Code generation + review
│  └──────────────────┘   │
│                         │
│  ┌──────────────────┐   │
│  │ Analytics Agent  │   │  ← DuckDB queries + insights
│  └──────────────────┘   │
│                         │
└─────────┬───────────────┘
          │
          ▼
   Collaborative Output
   (Flask Web UI)
```

---

## Features

- **Multi-Agent Collaboration** — CrewAI orchestrates agents with defined roles and goals
- **DuckDB Analytics** — SQL-powered data analysis with the embedded analytics engine
- **Web Interface** — Flask-served UI for task submission and result viewing
- **Modular Design** — Each agent in its own module under `agents/`
- **Configurable Crew** — Roles, goals, and tools defined in `config.py`

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Agent Framework | CrewAI |
| Database | DuckDB |
| Backend | Flask, Python |
| Frontend | HTML, CSS |
| Coordination | CrewAI Task + Crew abstraction |

---

## Quick Start

```bash
git clone https://github.com/iampriyabrat14/Crewai-AI-Research-Code-Assistant.git
cd Crewai-AI-Research-Code-Assistant
pip install -r requirements.txt
cp .env.example .env   # Add your LLM API key
python app.py
```

Open `http://localhost:5000` — submit a task and watch the agents collaborate.

---

## Project Structure

```
Crewai-AI-Research-Code-Assistant/
├── app.py          # Flask entrypoint
├── config.py       # Crew + agent configuration
├── agents/         # Individual agent definitions
├── crew/           # CrewAI crew assembly
├── db.py           # DuckDB connection + utilities
├── sql_utils.py    # SQL helpers
├── charts.py       # Data visualization
├── templates/      # HTML UI
├── static/         # CSS + JS
└── requirements.txt
```

---

## License

MIT © 2026 Priyabrat Dalbehera
