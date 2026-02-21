from pydantic import BaseModel
from typing import List, Optional

class QueryRequest(BaseModel):
    query: str
    language: Optional[str] = "en"

class QueryResponse(BaseModel):
    answer: str
    sources: List[str]
    language: str

class DocumentUpload(BaseModel):
    content: str
    metadata: dict
