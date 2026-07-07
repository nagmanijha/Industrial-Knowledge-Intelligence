from config import settings
from typing import List, Dict, Any

try:
    import chromadb
except ImportError:
    chromadb = None

class VectorStoreManager:
    def __init__(self):
        self.client = None
        self.collection = None
        if chromadb:
            self.client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)
            self.collection = self.client.get_or_create_collection("nexus_iq")

    def add_document_chunks(self, chunks: List[Any], metadata: Dict[str, Any]):
        if not self.collection:
            return
        
        ids = [c.id for c in chunks]
        documents = [c.content for c in chunks]
        metadatas = [metadata for _ in chunks]
        
        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )

    def search(self, query: str, top_k: int = 5, filters: dict = None) -> List[Any]:
        if not self.collection:
            return []
        
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k,
            where=filters
        )
        return results

    def hybrid_search(self, query: str, graph_context: Any):
        return self.search(query)

vector_store = VectorStoreManager()
