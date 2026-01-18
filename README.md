# 🤖 Self-Improving AI Agent (Local)

A local AI application that runs a self-improving agent using **Streamlit** for the UI and **Ollama** for local large language models.

The agent accepts user tasks, applies feedback-driven improvements, and displays structured outputs — all **offline**, without any cloud APIs.

---

## 🚀 Features

- Local AI agent (no OpenAI / no internet required)
- Streamlit-based interactive UI
- Dynamic model selection (TinyLLaMA, Gemma, etc.)
- Self-improving behavior using feedback and memory
- One-click launcher for easy usage
- Clean separation of UI and agent logic

---

## 🧠 How It Works

1. User enters a task in the Streamlit UI
2. UI writes task and selected model to files
3. Agent reads the task and processes it using Ollama
4. Output is generated and saved in structured format
5. UI displays the response, improvements, and notes

---

## 🛠 Tech Stack

- **Python**
- **Streamlit** – UI
- **Ollama** – Local LLM execution
- **Git & GitHub**

---

## ▶️ How to Run (Offline)

### Prerequisites
- Python 3.10+
- Ollama installed
- At least one model pulled (e.g. `tinyllama`)

### Run the App
```bash
start_app.bat
