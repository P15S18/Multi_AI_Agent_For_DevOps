# 🤖 Multi-Agent AI Assistant for DevOps & AIOps

AI-powered multi-agent assistant built using **Strands AI Framework**, **Ollama**, **Llama 3.2**, **ChromaDB**, and **Sentence Transformers**.

### 🚀 Features

- 🧠 Multi-Agent Architecture
- 💾 Persistent Memory (ChromaDB)
- 🔍 Semantic Search
- 🤖 Local LLM Inference (Ollama)
- ☁️ DevOps & Cloud Assistant
- 🌦️ Weather Information Tool
- 📚 Context-Aware Conversations
- 🔒 Fully Local Execution

---

## 🚀 Architecture

```text
                    User Query
                         │
                         ▼
               Query Routing Layer
                         │
      ┌──────────────────┼──────────────────┐
      │                  │                  │
      ▼                  ▼                  ▼
 Weather Agent      DevOps Agent     General Agent
      │                  │                  │
      └──────────────────┼──────────────────┘
                         ▼
               Semantic Memory Search
                    (ChromaDB)
                         ▼
              Context Injection Layer
                         ▼
                 Ollama (Llama 3.2)
                         ▼
                  AI Response
                         ▼
                Store Memory Vector
```


## 📦 Project Structure

```text
Multi_AI_Agent/
│
├── agent_memory.py
├── weather_service.py
├── vector_store.py
│
├── chroma_db/
│
├── models/
│   └── all-MiniLM-L6-v2
│
├── requirements.txt
├── README.md
│
└── venv/
```

---

## ⚡ Quick Start

### Clone Repository

```bash
git clone <repo-url>
cd Multi_AI_Agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama Model

```bash
ollama pull llama3.2
```

### Run Application

```bash
python agent_memory.py
```

---

## 💬 Example Queries

### DevOps

```text
Explain Kubernetes Ingress
```

```text
Difference between Deployment and StatefulSet
```

### Weather

```text
Current weather in Pune
```

```text
Temperature in Singapore
```

### Memory

```text
I work on AWS and Kubernetes
```

```text
What technologies do I work on?
```

---

## 🧠 Memory Flow

```text
Conversation
    │
    ▼
Generate Embedding
    │
    ▼
Store in ChromaDB
    │
    ▼
Semantic Search
    │
    ▼
Retrieve Context
    │
    ▼
Inject Into Prompt
```

---

## 🔥 Tech Stack

| Component | Technology |
|------------|------------|
| Agent Framework | Strands AI |
| LLM Runtime | Ollama |
| Model | Llama 3.2 |
| Vector DB | ChromaDB |
| Embeddings | Sentence Transformers |
| Weather Service | Open-Meteo |
| Language | Python |

---

## 🚀 Roadmap

- [x] Multi-Agent Routing
- [x] Persistent Memory
- [x] Semantic Search
- [x] Ollama Integration
- [x] Weather Tool


---

## 👨‍💻 Author

Built as a POC for:

- Agentic AI
- AIOps
- DevOps Automation
- Local LLM Architectures
- Enterprise AI Assistants