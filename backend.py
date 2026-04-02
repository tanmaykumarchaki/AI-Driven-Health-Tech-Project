# backend.py

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from parser import PrescriptionParser
from recursor import DrugExtractor
from rag import RAGEngine
class ChatRequest(BaseModel):
    message:str
    
# Initialize FastAPI app
app = FastAPI(
    title="AI Prescription Analyzer",
    description="RAG-based HealthTech API",
    version="1.0"
)

# Initialize modules
parser = PrescriptionParser()
extractor = DrugExtractor()
rag = RAGEngine()


# 📥 Request Schema
class PrescriptionInput(BaseModel):
    text: str


# 🏥 Health Check Endpoint
@app.get("/")
def health_check():
    return {"status": "API is running 🚀"}


# 🧠 Main Endpoint
@app.post("/analyze")
def analyze_prescription(input_data: PrescriptionInput):
    try:
        raw_text = input_data.text.strip()

        if not raw_text:
            raise HTTPException(status_code=400, detail="Empty prescription text")

        # Step 1: Parse
        cleaned_text = parser.parse(raw_text)

        # Step 2: Extract Drugs
        drugs = extractor.extract(cleaned_text)
        normalized_drugs = extractor.normalize(drugs)

        if not normalized_drugs:
            return {
                "message": "No known drugs detected",
                "cleaned_text": cleaned_text
            }

        # Step 3: Build Query
        query = " ".join(normalized_drugs)

        # Step 4: Run RAG
        rag_output = rag.run(query)

        return {
            "input_text": raw_text,
            "cleaned_text": cleaned_text,
            "extracted_drugs": normalized_drugs,
            "rag_response": rag_output
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/predict")
def chat(req: ChatRequest):
    context = req.message  # extend later with history
    result = rag.run(context)
    return result