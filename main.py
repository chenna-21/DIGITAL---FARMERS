from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import QueryRequest, QueryResponse, DocumentUpload
from rag import get_answer, ingest_document
import uvicorn
import os

app = FastAPI(title="AgriBot API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to AgriBot Backend"}
@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/chat", response_model=QueryResponse)
def chat(request: QueryRequest):
    try:
        answer, sources = get_answer(request.query, request.language)
        return QueryResponse(answer=answer, sources=[str(s) for s in sources], language=request.language or "en")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/upload")
def upload_document(doc: DocumentUpload):
    try:
        success = ingest_document(doc.content, doc.metadata)
        return {"status": "success", "message": "Document ingested"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
