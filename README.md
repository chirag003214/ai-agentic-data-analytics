# AI Agentic Data Analytics

A **dataset-agnostic, agent-based AI analytics system** built using **LangGraph** and **open-source / local LLMs** to generate explainable, business-ready insights from tabular data.

This project demonstrates how **classical data analytics** (EDA, statistics, ML) can be combined with **LLM reasoning** in a structured, hallucination-aware pipeline suitable for real-world decision-making.

---

## 🚀 Key Features

- 🧠 **Agentic architecture** using LangGraph
- 📊 **Automatic EDA, statistics, and ML modeling**
- 📚 **RAG grounding** over dataset schema
- 🛡 **Self-critique & hallucination detection**
- 📤 **Power BI / Tableau–ready CSV exports**
- 🔒 Uses **open-source / local LLMs only** (no OpenAI APIs)
- 🧪 **CI-enabled notebook execution** (GitHub Actions)
- ⚙️ Works with **any CSV dataset**

---

## 🧩 Architecture

Profiler → Planner (RAG) → EDA → Statistics → ML → Visualization
→ Insight Generation → Self-Critique → Confidence Scoring

yaml
Copy code

---

## 🎯 Design Principle

- LLMs **only interpret computed results**, not raw data  
- This prevents hallucinations and ensures **explainable, reproducible insights**

---

## 📁 Repository Structure

ai-agentic-data-analytics/
│
├── notebooks/
│ └── agentic_analytics_final.ipynb
│
├── src/
│ ├── graph.py # LangGraph orchestration
│ ├── agents.py # Analytics & reasoning agents
│ ├── rag.py # FAISS-based RAG
│ └── utils.py # Helper utilities
│
├── data/
│ └── sample.csv
│
├── bi_exports/
│
├── requirements.txt
├── README.md
└── .github/workflows/ci.yml

yaml
Copy code

---

## ⚙️ How to Run Locally

### 1️⃣ Install dependencies

pip install -r requirements.txt

shell
Copy code

### 2️⃣ Open the notebook

jupyter notebook notebooks/agentic_analytics_final.ipynb

yaml
Copy code

### 3️⃣ Upload any CSV dataset

Run the cells and provide:
- A CSV dataset
- A natural-language query (e.g. “What are the key drivers?”)

---

## 📊 BI Integration (Power BI / Tableau)

The pipeline exports structured CSV files that can be directly imported into:

- Power BI
- Tableau

These outputs support dashboards for:
- Feature distributions
- Group-level comparisons
- Target-driver relationships
- Model-driven insights

---

## 🔄 CI / CD

This repository includes a **GitHub Actions workflow** that:

- Installs dependencies
- Executes the notebook end-to-end
- Fails if any cell breaks

This ensures reproducibility and reliability.

---

## 🌍 Deployment

The project is designed for **CPU-only deployment** using **HuggingFace Spaces**.

A lightweight `app.py` wrapper exposes a public demo, while the notebook remains the core analytical engine.

---

## 🧠 Use Cases

- Business intelligence & analytics
- Research data analysis
- Policy and economic studies
- Automated reporting
- Explainable AI systems

---

## 🧑‍💻 Tech Stack

- Python
- LangGraph
- Transformers (HuggingFace)
- FAISS
- Scikit-learn
- Pandas / NumPy
- GitHub Actions
- HuggingFace Spaces

---


