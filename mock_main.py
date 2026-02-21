from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import random

app = FastAPI(title="AgriBot Mock API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str
    language: str = "en"

class DocumentUpload(BaseModel):
    content: str
    metadata: dict = {}

@app.get("/")
def read_root():
    return {"message": "Welcome to AgriBot Backend (MOCK)"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/chat")
def chat(request: QueryRequest):
    responses = [
        "This is a mock response from the backend. The connection is working!",
        "I received your query: '{}'. However, I am running in mock mode because the AI engine dependencies couldn't load.".format(request.query),
        "Backend connectivity verified. You can now focus on fixing the Python environment."
    ]
    return {
        "answer": random.choice(responses),
        "sources": ["mock_source.txt"],
        "language": request.language
    }

@app.post("/upload")
def upload_document(doc: DocumentUpload):
    return {"status": "success", "message": "Mock document upload successful"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
