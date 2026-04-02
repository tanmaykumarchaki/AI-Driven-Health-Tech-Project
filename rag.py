# rag.py

import os

import os
from click import prompt
from google import genai
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests
import json
import re

from typer import prompt


class RAGEngine:
    def __init__(self, index_path="vectorstore/index.faiss",
                 docs_path="vectorstore/docs.npy",
                 model_name="all-MiniLM-L6-v2"):
        

        self.embedder = SentenceTransformer(model_name)

        if not os.path.exists(index_path) or not os.path.exists(docs_path):
            raise FileNotFoundError(
                "❌ Vectorstore missing. Run build_vectorstore.py first."
            )

        self.index = faiss.read_index(index_path)
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    # 🔍 Step 1: Embed Query
    
    def embed_query(self, query):
        return self.embedder.encode([query])

    # 📚 Step 2: Retrieve Relevant Documents
    def retrieve(self, query, top_k=5):
        query_vec = self.embed_query(query)

        distances, indices = self.index.search(query_vec, top_k)

        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.docs):  # Safety check
                results.append({
                    "content": str(self.docs[idx]).strip(),
                    "score": float(distances[0][i])
                })

        return results

    # 🧠 Step 3: Filter Low-Quality Results
    def filter_results(self, retrieved_docs, threshold=1.5):
        filtered = [doc for doc in retrieved_docs if doc["score"] < threshold]

        # fallback if everything filtered out
        return filtered if filtered else retrieved_docs

    # 🧠 Step 4: Build Prompt
    def build_prompt(self, prescription_text, retrieved_docs):
        context = "\n".join([doc["content"] for doc in retrieved_docs])

        prompt = f"""
You are a SAFE medical assistant AI.

STRICT RULES:
- Do NOT diagnose diseases
- Only explain medicines using given context
- If unsure, say "Consult a doctor"
- Do NOT hallucinate

Prescription:
{prescription_text}

Medical Knowledge:
{context}

TASK:
Extract medicines and explain them.

Return ONLY valid JSON:

[
  {{
    "medicine": "",
    "use": "",
    "side_effects": "",
    "warning": ""
  }}
]
"""
        return prompt

    def filter_results(self, retrieved_docs, threshold=1.2):
        return sorted(
            [doc for doc in retrieved_docs if doc["score"] < threshold],
                    key=lambda x: x["score"])[:3]
                    
    # 🤖 Step 5: Generate Response (Ollama - Mistral)
    def generate(self, prompt):
        try:
            response = self.client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt)

            return response.text.strip()

 

        except Exception as e:
            return f"⚠️ Gemini Error: {str(e)}"

    # 🧾 Step 6: Ensure JSON Output (VERY IMPORTANT)
    def parse_output(self, raw_output):
        try:
            return json.loads(raw_output)
        except:
            # fallback if model messes up JSON
            match = re.search(r"\[.*\]",raw_output,re.DOTALL)

            if match:
                try:
                    return json.loads(match.group())
                except:
                    pass

            return{
                "error":"invalid JSON",
                "raw_output": raw_output
            }

    # 🚀 Step 7: Full Pipeline
    def run(self, prescription_text):
        # Step 1: Retrieve
        retrieved_docs = self.retrieve(prescription_text)

        # Step 2: Filter
        filtered_docs = self.filter_results(retrieved_docs)

        # Step 3: Build Prompt
        prompt = self.build_prompt(prescription_text, filtered_docs)

        # Step 4: Generate
        raw_output = self.generate(prompt)

        # Step 5: Parse JSON
        structured_output = self.parse_output(raw_output)

        return {
            "query": prescription_text,
            "retrieved_docs": filtered_docs,
            "result": structured_output
        }