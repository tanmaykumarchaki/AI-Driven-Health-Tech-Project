# 🧠 AI Health Risk Predictor & Prescription Analyzer

A full-stack AI system that combines **health risk prediction** and **prescription analysis** using **LLM-powered intelligence (Gemini API)**.

---

## 🚀 Features

- 📊 Predict health risk based on lifestyle data  
- 💊 Analyze doctor prescriptions using AI  
- 🧠 Explain medicines using RAG (Retrieval-Augmented Generation)  
- ⚠️ Detect basic drug interactions  
- 🔁 What-if simulation (lifestyle changes → risk impact)  
- 💬 Terminal-based AI assistant (CLI chatbot)  
- 💬 AI-generated insights using Gemini  

---

## 🏗️ Tech Stack

- **Frontend:** Streamlit  
- **Backend:** FastAPI  
- **LLM:** Google Gemini API  
- **Vector DB:** FAISS  
- **Embeddings:** Sentence Transformers  
- **CLI Interface:** Python (Terminal-based AI assistant)

---

## 📂 Project Structure
.
├── app.py # Streamlit frontend
├── backend.py # FastAPI backend
├── rag.py # RAG engine
├── recursor.py # Drug extraction + interactions
├── parser.py # Prescription text cleaning
├── cli_ai.py # Terminal-based AI assistant
├── requirements.txt
└── README.md
