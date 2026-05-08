# 🤖 Agentic AI Chatbot

> A conversational AI chatbot built using **LangGraph**, **LangChain**, and **NVIDIA-hosted LLMs** — featuring stateful memory, graph-based orchestration, and a modular architecture.

---

## ✨ Features

- 🧠 **Stateful Conversation** — Persistent memory across turns
- 🔀 **LangGraph Workflow Orchestration** — Node-based agent routing
- ⚡ **NVIDIA Qwen Model Integration** — Cloud-hosted model inference
- 💾 **Persistent Memory** — State saved between sessions
- 🧩 **Modular Architecture** — Clean, extendable codebase

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| LLM Framework | LangChain |
| Orchestration | LangGraph |
| Model | NVIDIA Qwen (via NVIDIA AI Foundation) |
| Language | Python 3.10+ |

---

## 📁 Project Structure

```
agentic-ai-chatbot/
├── notebooks/
│   └── chatbot.ipynb       # Interactive notebook
├── src/
│   ├── graph_builder.py    # LangGraph graph construction
│   ├── llm.py              # NVIDIA LLM config
│   ├── nodes.py            # Graph node definitions
│   └── state.py            # Conversation state schema
├── app.py                  # Entry point
├── .env.example            # Env variable template
├── requirements.txt
└── .env                    # Local secrets (not committed)
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/agentic-ai-chatbot.git
cd agentic-ai-chatbot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=your_api_key_here
```

> 🔑 Get your API key from [NVIDIA AI Foundation](https://build.nvidia.com/)

---

## 🚀 Run

```bash
python app.py
```

---

## 🔄 Architecture Flow

```
User Input → LangChain → LangGraph → NVIDIA Qwen LLM → Memory → Response
                              │
                    ┌─────────┴─────────┐
                    │   Graph Nodes     │
                    │  (Router/Agent)   │
                    └───────────────────┘
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgements

- [LangChain](https://www.langchain.com/)
- [LangGraph](https://www.langchain.com/langgraph)
- [NVIDIA AI Foundation](https://build.nvidia.com/)
