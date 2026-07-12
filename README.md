# 🤖 TestMind AI RAG Evaluator

An enterprise-style Retrieval-Augmented Generation (RAG) evaluation platform built for AI-Augmented Software Testing.

This project demonstrates how modern AI systems can retrieve information from documents, answer user questions, and evaluate response quality using multiple evaluation frameworks.

Designed as a portfolio project for SDET, QA Automation, and AI-Augmented Testing roles.

---

# Features

## Fast RAG Chat

* Interactive chat interface
* Local LLM using Ollama
* Semantic document search
* FAISS vector database
* Source document tracking
* Retrieved chunk visualization
* Similarity scoring
* Chat history

## Fast RAG Chat - Screenshot for Reference:
### Fast RAG Chat - Dashboard
<img width="999" height="550" alt="image" src="https://github.com/user-attachments/assets/9bfcb26d-0e50-4a89-bde5-4e4f8384c917" />

---


### Fast RAG Chat - Retrieved Chunks
<img width="999" height="550" alt="image" src="https://github.com/user-attachments/assets/a7aeceb4-bf65-4d5b-82d4-4ceb26587100" />

---

### Addition Features
After code change: Rerun, Auto-Rerun, Clean Cache, Backgroud Color change

<img width="350" height="400" alt="image" src="https://github.com/user-attachments/assets/1517684a-c095-4085-9727-95fe966630bd" />

---

### Mobile View

<img width="450" height="700" alt="image" src="https://github.com/user-attachments/assets/9f880cb0-e026-4eee-b11a-bd1a06af4bcd" />

---

<img width="450" height="700" alt="image" src="https://github.com/user-attachments/assets/510c06dd-00ad-4b03-8f6e-b84e408a2ad1" />

---

<img width="450" height="700" alt="image" src="https://github.com/user-attachments/assets/85e3dc7f-33e2-4431-98d3-559d2ff8f963" />


---

## AI Evaluation Dashboard

Evaluate every response using multiple quality metrics.

### Available Tabs

* Sources
* Retrieved Chunks
* Evaluation Metrics
* Reports

---

## DeepEval Metrics

* Answer Relevancy
* Faithfulness
* Hallucination Detection

---

## RAGAS Evaluation

* Context Precision
* Context Recall
* Faithfulness
* Answer Relevancy

---

## Report Generation

Generate downloadable reports including:

* HTML Report
* CSV Report
* JSON Results

---

# Architecture

```
                 User Question
                      │
                      ▼
                 Streamlit UI
                      │
                      ▼
                 RAG Pipeline
                      │
        ┌─────────────┴─────────────┐
        │                           │
        ▼                           ▼
 Document Loader             Vector Store (FAISS)
        │                           │
        └─────────────┬─────────────┘
                      ▼
               Semantic Search
                      ▼
                 Ollama LLM
                      ▼
                  Response
                      ▼
          DeepEval + RAGAS Evaluation
                      ▼
           HTML / CSV / JSON Reports
```

## Screenshot for Reference: 
### AI Evaluation Dashboard

- **Before Search**

<img width="900" height="550" alt="Screenshot 2026-07-12 143711" src="https://github.com/user-attachments/assets/710eb0f3-d1c8-4df2-a9a1-20f9d986b8b7" />

---

### Runtime Upload and Use for Retrieval

<img width="900" height="550" alt="Screenshot 2026-07-12 143737" src="https://github.com/user-attachments/assets/aa25e486-0cfb-4985-b497-98ae51831495" />

---

**Runtimme or Local for Retrieval Data**

<img width="333" height="800" alt="Screenshot 2026-07-12 143756" src="https://github.com/user-attachments/assets/42ab5894-1298-46b9-ad12-ad3fdfcdf3d6" />
<img width="333" height="800" alt="Screenshot 2026-07-12 143803" src="https://github.com/user-attachments/assets/3c04cd16-9c31-4477-99ce-dcaceccb68b6" />
<img width="333" height="800" alt="Screenshot 2026-07-12 143819" src="https://github.com/user-attachments/assets/1f34a70e-b82e-4cf0-a73e-a168e4e99a82" />

---

 - **After Search**

<img width="900" height="550" alt="Screenshot 2026-07-12 143335" src="https://github.com/user-attachments/assets/022976b2-e014-4581-b35e-6a4732ec5bbf" />

---



### AI Evaluation Dashboard - Retrieved Chunks
<img width="900" height="550" alt="Screenshot 2026-07-12 143425" src="https://github.com/user-attachments/assets/a7157503-e8bc-4900-815e-7df7d37c2a5d" />

---

 - **Retrieved Chunks in Detail**

<img width="900" height="800" alt="Screenshot 2026-07-12 143503" src="https://github.com/user-attachments/assets/8794985e-7e19-483b-a014-c6900f8c75a9" />

---

### AI Evaluation Dashboard - Metrics
<img width="900" height="800" alt="Screenshot 2026-07-12 143519" src="https://github.com/user-attachments/assets/b2dbb66f-d192-4640-a125-3e523b81cadf" />

---

### AI Evaluation Dashboard - Reports
<img width="900" height="800" alt="Screenshot 2026-07-12 143531" src="https://github.com/user-attachments/assets/67316426-8f72-461f-af5a-2a2a13b45a9f" />

---

 - **HTML REPORT**

<img width="1020" height="1830" alt="screencapture-file-C-Users-Public-Downloads-report-1-html-2026-07-12-14_35_49" src="https://github.com/user-attachments/assets/d4b90f3c-edd1-4e7d-b3bd-be0fa3657530" />


---

# Tech Stack

| Category         | Technology           |
| ---------------- | -------------------- |
| Language         | Python 3.12          |
| UI               | Streamlit            |
| LLM              | Ollama (llama3.1:8b) |
| Embeddings       | all-MiniLM-L6-v2     |
| Vector Database  | FAISS                |
| Evaluation       | DeepEval             |
| Evaluation       | RAGAS                |
| PDF Parsing      | PyPDF                |
| Document Loading | LangChain            |
| Reports          | HTML, CSV, JSON      |

---

# Project Structure

```
TestMind-AI-RAG-Evaluator
│
├── app/
│   ├── streamlit_chat.py
│   └── streamlit_app.py
│
├── documents/
│
├── evaluation/
│   ├── deepeval/
│   └── ragas/
│
├── src/
│
├── tests/
│
├── reports/
│
├── results/
│
├── requirements.txt
│
└── run_all_evaluations.py
```

---

# Screenshots

## Fast RAG Chat

* Chat Interface
* Source Documents
* Retrieved Chunks

*(Add screenshots here after uploading them to the repository.)*

---

## Evaluation Dashboard

* Metrics
* Reports
* Chunk Analysis

*(Add screenshots here after uploading them to the repository.)*

---

# Installation

## Clone Repository

```bash
git clone https://github.com/MK-MAN0JKUMAR/TestMind-AI-RAG-Evaluator.git

cd TestMind-AI-RAG-Evaluator
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

Install Ollama.

Start the Ollama server:

```bash
ollama serve
```

Download the model:

```bash
ollama pull llama3.1:8b
```

Verify installation:

```bash
ollama list
```

---

# Run Applications

## Fast RAG Chat

```bash
streamlit run app/streamlit_chat.py
```

---

## Evaluation Dashboard

```bash
streamlit run app/streamlit_app.py
```

---

# Evaluation

Run all evaluations:

```bash
python run_all_evaluations.py
```

Generated files include:

* HTML Report
* CSV Report
* JSON Results

---

# Sample Documents

The repository includes sample documents for demonstration:

* Python
* Selenium
* Playwright
* Health

You can replace these with your own TXT or PDF documents.

---

# Git Workflow

## Check Status

```bash
git status
```

---

## Stage Files

```bash
git add .
```

---

## Commit

```bash
git commit -m "Your commit message"
```

---

## Push

```bash
git push
```

---

## Create Development Branch

```bash
git checkout -b develop

git push -u origin develop
```

---

## Switch Branch

```bash
git checkout main

git checkout develop
```

---

## Merge Changes

```bash
git checkout main

git merge develop
```

---

# Requirements

Main dependencies include:

* streamlit
* langchain
* faiss-cpu
* sentence-transformers
* ollama
* deepeval
* ragas
* pandas
* pypdf

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

# Learning Outcomes

This project demonstrates practical experience with:

* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Vector Databases
* Local LLM Integration
* AI Evaluation
* Hallucination Detection
* Streamlit UI Development
* Enterprise Project Structure
* Report Generation
* AI-Augmented Testing

---

# Future Roadmap

## Version 1.1

* Runtime document upload
* Incremental FAISS indexing
* Session-based document ingestion

---

## Version 1.2

* Image upload
* OCR support
* Image + Text RAG

---

## Version 2.0

* Multi-LLM support
* OpenAI integration
* Groq integration
* Claude integration
* Configuration panel
* Persistent chat history
* Authentication
* Docker support
* CI/CD pipeline

---

# Repository

GitHub Repository

```
https://github.com/MK-MAN0JKUMAR/TestMind-AI-RAG-Evaluator
```

---

# License

This project is intended for educational purposes and portfolio demonstration.
