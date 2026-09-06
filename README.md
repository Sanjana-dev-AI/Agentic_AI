# AI Knowledge Team

> A focused multi-agent workspace for coding, research, health, and education questions.

<p align="center">
	<img src="docs/ai-knowledge-team.png" alt="AI Knowledge Team Streamlit workspace" width="100%" />
</p>

## Overview

AI Knowledge Team is a Streamlit chat workspace powered by Agno and Groq. It routes questions to specialist agents and keeps the conversation experience organized with searchable chat history, renameable conversations, responsive navigation, and a focused dark interface.

## Highlights

- **Multi-agent routing**: coding, general knowledge, health, and education specialists.
- **Conversation history**: save, search, rename, and reopen previous chats.
- **Responsive workspace**: desktop sidebar plus a mobile-friendly slide-out navigation drawer.
- **Readable chat UI**: highlighted user and assistant messages with visible markdown and code blocks.
- **Routing modes**: automatic routing or a selected specialist focus.
- **Graceful fallback**: common Java coding requests remain useful when the model service is temporarily unavailable.

## Architecture

```text
Streamlit UI
		|
		v
Knowledge Team (Agno)
		|
		+-- Coding Agent
		+-- General Knowledge Agent
		+-- Health Agent
		+-- Education Agent
		|
		v
Groq model
```

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/sanjana012s/Agentic_AI.git
cd Agentic_AI
```

### 2. Install the packages

Use the Python environment where Streamlit is installed, then install the project dependencies:

```bash
pip install streamlit python-dotenv agno groq
```

### 3. Configure Groq

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep `.env` private and do not commit it.

### 4. Start the app

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

## Using the Workspace

1. Ask a question in the chat input.
2. Choose **Auto route** or a specialist focus from the sidebar.
3. Start a fresh thread with **New conversation**.
4. Search or rename saved conversations from **Chat history**.
5. Reopen a saved conversation to restore its complete message thread.

## Project Files

| File | Purpose |
| --- | --- |
| `app.py` | Main Streamlit application and agent team interface |
| `agent.py` | Standalone travel-agent example using DuckDuckGo tools |
| `finance.py` | Standalone finance-agent example using market tools |
| `team.py` | Team and translation-agent experiments |
| `docs/ai-knowledge-team.png` | Application screenshot used in this README |

## Notes

- The main UI uses the `qwen/qwen3.6-27b` model through Groq.
- Health responses are educational and are not a substitute for professional medical advice.
- Conversation history is stored in Streamlit session state and lasts for the active app session.

## License

No license has been specified for this repository yet.