import fitz
import uuid
import os
from datetime import datetime
from app.models.document import Document, DocumentChunk, DocType

class DocumentProcessor:
    def process_document(self, file_path: str, doc_type: DocType, title: str = "Unknown") -> Document:
        content = ""
        try:
            if file_path.lower().endswith('.pdf'):
                doc_pdf = fitz.open(file_path)
                for page in doc_pdf:
                    content += page.get_text() + "\n"
                doc_pdf.close()
            else:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
        except Exception as e:
            print(f"Extraction error: {e}")
            content = f"Fallback content for {file_path}. Processing failed."
            
        doc = Document(
            id=str(uuid.uuid4()),
            title=title,
            doc_type=doc_type,
            content=content.strip(),
            file_path=file_path,
            upload_date=datetime.now(),
            entities_extracted=False,
            metadata={"processed": True, "length": len(content)}
        )
        return doc
        
    def chunk_document(self, document: Document, chunk_size: int = 1500, overlap: int = 200) -> list[DocumentChunk]:
        chunks = []
        text = document.content
        if not text:
            return chunks
            
        start = 0
        idx = 0
        while start < len(text):
            end = start + chunk_size
            chunk_content = text[start:end]
            chunks.append(DocumentChunk(
                id=str(uuid.uuid4()),
                document_id=document.id,
                content=chunk_content,
                chunk_index=idx
            ))
            idx += 1
            start += chunk_size - overlap
            
        return chunks

processor = DocumentProcessor()


