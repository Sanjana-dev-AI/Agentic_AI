# 🤖 AI Knowledge Team

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Agno](https://img.shields.io/badge/Agno-Multi--Agent-0B5FFF)](https://agno.com/)
[![Groq](https://img.shields.io/badge/Groq-Qwen_3.6-F55036)](https://groq.com/)
[![License](https://img.shields.io/badge/License-Not_Specified-lightgrey)](#-license)

**One chat. Four specialists. A focused answer.**

AI Knowledge Team is an interactive Streamlit workspace that routes every question to the most suitable specialist: coding, general knowledge, health, or education.

[🚀 Quick Start](#-quick-start) · [✨ Features](#-features) · [🧠 How It Works](#-how-it-works) · [💬 Try It](#-try-it) · [🛠 Troubleshooting](#-troubleshooting)

</div>

---

<p align="center">
  <img src="docs/ai-knowledge-team.png" alt="AI Knowledge Team dashboard" width="100%" />
</p>

> [!NOTE]
> The current main app is [`app.py`](app.py). Other Python files are standalone agent experiments and examples.

## 🧭 Table of Contents

- [Why AI Knowledge Team?](#-why-ai-knowledge-team)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Quick Start](#-quick-start)
- [Try It](#-try-it)
- [Workspace Guide](#-workspace-guide)
- [Project Map](#-project-map)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Safety Notes](#-safety-notes)
- [License](#-license)

## 💡 Why AI Knowledge Team?

Instead of using a generic chat for every task, this app gives each request a clear specialist:

| Your request | Routed to | What you get |
| --- | --- | --- |
| "Fix this Python bug" | **Coding Agent** | Runnable code, concise explanation, and debugging help |
| "Explain black holes" | **General Knowledge Agent** | Clear facts and simple examples |
| "How can I improve my sleep?" | **Health Agent** | General wellness guidance with a safety-aware tone |
| "Teach me recursion" | **Education Agent** | Step-by-step learning with examples |

## ✨ Features

- 🧠 **Smart team routing** — the Agno team delegates requests to the best specialist.
- 🎯 **Manual focus modes** — choose Coding, Knowledge, Health, or Education from the sidebar.
- 💬 **Persistent in-session chat** — keep the current conversation visible while you work.
- 🗂️ **Conversation history** — save, search, reopen, and rename chats.
- 🖱️ **One-click starter prompts** — jump into coding, research, wellness, or learning.
- 📱 **Responsive workspace** — desktop sidebar and mobile-friendly navigation.
- 🎨 **Polished dark UI** — readable markdown, code blocks, chat cards, and live status.
- 🛡️ **Graceful fallback** — a Java two-number example remains available when the model service is unreachable.

## 🧠 How It Works

```mermaid
flowchart LR
    U[User question] --> UI[Streamlit workspace]
    UI --> T[Knowledge Team]
    T --> C[Coding Agent]
    T --> G[General Knowledge Agent]
    T --> H[Health Agent]
    T --> E[Education Agent]
    C --> M[Groq / Qwen 3.6]
    G --> M
    H --> M
    E --> M
    M --> UI
```

The team leader reads the request, delegates it to the appropriate member, and returns one concise final answer. The UI can also add a specialist-focus instruction before the request reaches the team.

<details>
<summary><strong>🔍 See the routing rules</strong></summary>

| Request type | Specialist |
| --- | --- |
| Programming, debugging, code review | Coding Agent |
| Facts, concepts, explanations | General Knowledge Agent |
| Wellness and general health | Health Agent |
| Study, math, science, tutorials | Education Agent |

</details>

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Sanjana-dev-AI/Agentic_AI.git
cd Agentic_AI
```

### 2. Create a virtual environment

<details>
<summary><strong>Windows (PowerShell)</strong></summary>

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

</details>

<details>
<summary><strong>macOS / Linux</strong></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

</details>

### 3. Install dependencies

```bash
pip install streamlit python-dotenv agno groq
```

### 4. Add your Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

> [!IMPORTANT]
> Never commit your `.env` file or share your API key. `.env` is already excluded by `.gitignore`.

### 5. Launch the workspace

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit, usually:

```text
http://localhost:8501
```

## 💬 Try It

Copy a prompt into the chat box and see how the team responds:

<details open>
<summary><strong>💻 Coding</strong></summary>

```text
Review this Python function, explain the bug, and give me a complete corrected version.
```

</details>

<details>
<summary><strong>🔬 General knowledge</strong></summary>

```text
Explain quantum computing in simple language with a real-world analogy.
```

</details>

<details>
<summary><strong>🩺 Wellness</strong></summary>

```text
Give me practical, evidence-based ways to improve sleep quality.
```

</details>

<details>
<summary><strong>🎓 Learning</strong></summary>

```text
Teach me recursion step by step with one Python example.
```

</details>

## 🧭 Workspace Guide

1. **Choose a route** — use **Auto route** for automatic delegation or select a specialist focus.
2. **Ask a question** — type in the chat input or click a starter prompt.
3. **Start a fresh thread** — select **New conversation**.
4. **Find an old chat** — search chat history by title or message content.
5. **Rename a chat** — select it, edit the title, and click **Rename chat**.
6. **Restore a conversation** — reopen any saved chat to restore its messages.

> [!TIP]
> For the most predictable specialist selection, choose a manual focus mode from the sidebar.

## 🗂️ Project Map

| File | Purpose |
| --- | --- |
| [`app.py`](app.py) | Main AI Knowledge Team Streamlit application |
| [`coding_agent.py`](coding_agent.py) | Standalone coding/health/education team experiment |
| [`agent.py`](agent.py) | Travel agent example using DuckDuckGo tools |
| [`finance.py`](finance.py) | Finance agent example using DuckDuckGo and YFinance tools |
| [`memory.py`](memory.py) | SQLite-backed conversation memory experiment |
| [`team.py`](team.py) | Translator team experiments |
| [`ui.py`](ui.py) | Standalone YouTube analyzer Streamlit interface |
| [`youtube_analyzer.py`](youtube_analyzer.py) | YouTube analysis agent with YouTube tools |
| [`docs/ai-knowledge-team.png`](docs/ai-knowledge-team.png) | Dashboard screenshot used in this README |

## ⚙️ Configuration

The main app uses:

| Setting | Value |
| --- | --- |
| Model provider | Groq |
| Model | `qwen/qwen3.6-27b` |
| Team members | Coding, General Knowledge, Health, Education |
| Output format | Markdown |
| History storage | Streamlit session state |

The current app stores conversation history only for the active Streamlit session. Refreshing or restarting the app clears that history.

## 🛠 Troubleshooting

<details>
<summary><strong>❌ <code>GROQ_API_KEY</code> is missing</strong></summary>

Confirm that `.env` exists in the project root and contains:

```env
GROQ_API_KEY=your_key_here
```

Then restart Streamlit.

</details>

<details>
<summary><strong>❌ Import or module errors</strong></summary>

Activate your virtual environment and install the dependencies again:

```bash
pip install streamlit python-dotenv agno groq
```

</details>

<details>
<summary><strong>❌ The app cannot reach the AI service</strong></summary>

Check your internet connection, API key, and Groq account access. The app displays a friendly error for temporary service failures.

</details>

<details>
<summary><strong>❌ Port 8501 is already in use</strong></summary>

Run Streamlit on another port:

```bash
streamlit run app.py --server.port 8502
```

</details>

## 🛡️ Safety Notes

- Health answers are general educational information, not diagnosis or professional medical advice.
- For serious symptoms, emergencies, or personalized care, consult a qualified healthcare professional.
- AI-generated code should be reviewed and tested before production use.
- Never place secrets or private information in chat prompts.

## 📄 License

No license has been specified for this repository yet. Add a license before using the project in a way that requires redistribution rights.

---

<div align="center">

Built with Streamlit, Agno, and Groq · [Back to top](#-ai-knowledge-team)

</div>
