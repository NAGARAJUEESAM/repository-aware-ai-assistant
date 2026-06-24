# 🚀 Repository Aware AI Assistant

An AI-powered coding assistant that understands software repositories using Retrieval-Augmented Generation (RAG), semantic search, and impact analysis.

Built using **Qwen 3**, **Ollama**, **ChromaDB**, **Sentence Transformers**, and **Streamlit**.

---

## ✨ Features

### 🔍 Repository Q&A

Ask questions about a codebase in natural language.

Examples:

* Which controller handles student requests?
* Explain StudentService.java
* What framework is this project using?
* How is student information stored?

---

### 🧠 Semantic Code Search

Uses:

* Sentence Transformers
* Vector Embeddings
* ChromaDB

to retrieve the most relevant source code chunks before generating answers.

---

### ⚡ Impact Analysis

Ask:

> What breaks if I modify Student.java?

The assistant:

* Finds dependent files
* Identifies impacted components
* Explains risks
* Suggests testing areas

---

### 💬 General Chat

Supports non-repository questions by intelligently routing queries between:

* Repository RAG workflows
* General LLM conversations

---

### 🌐 Streamlit UI

Interactive chat interface built using Streamlit.

---

## 🏗 Architecture

Repository
↓
Chunking
↓
Embeddings
↓
ChromaDB
↓
Vector Search
↓
Context Retrieval
↓
Qwen 3
↓
Answer Generation

---

## 🛠 Tech Stack

* Python
* Qwen 3
* Ollama
* ChromaDB
* Sentence Transformers
* Streamlit
* Cloudflare Tunnel

---

## 📂 Project Structure

repository-aware-ai-assistant/

repository-aware-ai-assistant/
│
├── app.py
│
├── scripts/
│   ├── index_repo.py
│   ├── chat_repo.py
│   └── impact_analysis.py
│
├── screenshots/
│   ├── repo-chat.png
│   ├── impact-analysis.png
│   └── semantic-search.png
│
├── README.md
└── .gitignore
---

## 🚀 Getting Started

### Clone Repository

git clone <your-repository-url>

cd repository-aware-ai-assistant

### Create Virtual Environment

python3 -m venv venv

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

### Index Repository

Update the repository path inside:

scripts/index_repo.py

Then run:

python3 scripts/index_repo.py

### Start Application

streamlit run app.py

---

## 🧪 Example Questions

### Repository Questions

* Which controller handles requests?
* Explain Student.java
* Which service creates students?

### Impact Analysis

* What breaks if I modify Student.java?
* What is impacted by StudentService changes?

### General Questions

* What is Java?
* Explain Spring Boot.

---

## 📈 Future Enhancements

* Dependency Graph Visualization
* Multi-Repository Support
* Repository Upload Support

---

##Please refer the screenshots in screenshots folder.

