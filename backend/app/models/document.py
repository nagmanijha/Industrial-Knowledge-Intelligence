from enum import Enum
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

class DocType(str, Enum):
    MAINTENANCE_RECORD = "MAINTENANCE_RECORD"
    SOP = "SOP"
    INSPECTION_REPORT = "INSPECTION_REPORT"
    P_AND_ID = "P_AND_ID"
    INCIDENT_REPORT = "INCIDENT_REPORT"
    COMPLIANCE_DOC = "COMPLIANCE_DOC"
    OEM_MANUAL = "OEM_MANUAL"
    WORK_ORDER = "WORK_ORDER"

class DocumentChunk(BaseModel):
    id: str
    document_id: str
    content: str
    chunk_index: int
    embedding_id: Optional[str] = None

class Document(BaseModel):
    id: str
    title: str
    doc_type: DocType
    content: str
    file_path: Optional[str] = None
    upload_date: datetime
    entities_extracted: bool = False
    metadata: Dict[str, Any] = {}

class UploadResponse(BaseModel):
    message: str
    document: Document

