from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class Source(BaseModel):
    document_id: str
    document_title: str
    doc_type: str
    relevance_score: float
    excerpt: str

class ChatMessage(BaseModel):
    role: str
    content: str
    sources: List[Source] = []
    confidence: Optional[float] = None
    timestamp: datetime

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    context_filters: Dict[str, Any] = {}

class ChatResponse(BaseModel):
    response: str
    sources: List[Source]
    confidence: float
    suggested_questions: List[str]
    graph_context: Dict[str, Any] = {}
