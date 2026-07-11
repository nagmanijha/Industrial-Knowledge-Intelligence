from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import List, Any
from app.models.document import Document, DocType
from app.ingestion.document_processor import processor
from app.ingestion.entity_extractor import extractor
from app.ingestion.knowledge_graph_builder import graph_builder
from app.ingestion.vector_store import vector_store
import shutil
import os
from config import settings

router = APIRouter(prefix="/api/documents", tags=["documents"])

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    doc_type: DocType = Form(...),
    title: str = Form(None)
):
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Process text
    doc = processor.process_document(file_path, doc_type, title or file.filename)
    
    # Vectorize
    chunks = processor.chunk_document(doc)
    vector_store.add_document_chunks(chunks, metadata={"doc_id": doc.id, "type": str(doc_type)})
    
    # Extract Entities
    entities = extractor.extract_entities(doc.content, str(doc_type))
    relationships = extractor.extract_relationships(entities, doc.content)
    
    # Update Graph
    for e in entities:
        if doc.id not in e.document_ids:
            e.document_ids.append(doc.id)
    graph_builder.add_document(doc.id, entities, relationships)
    
    return {"message": "File processed successfully", "document": doc}

@router.get("/")
async def list_documents():
    return []

@router.get("/{doc_id}")
async def get_document(doc_id: str):
    return {"id": doc_id, "title": "Mock Document"}

@router.get("/{doc_id}/entities")
async def get_document_entities(doc_id: str):
    return []

@router.get("/stats")
async def document_stats():
    return {"total": 0, "by_type": {}}

