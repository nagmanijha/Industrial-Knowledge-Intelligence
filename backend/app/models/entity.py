from enum import Enum
from pydantic import BaseModel
from typing import List, Dict, Any

class EntityType(str, Enum):
    EQUIPMENT = "EQUIPMENT"
    PERSONNEL = "PERSONNEL"
    REGULATION = "REGULATION"
    PROCESS_PARAMETER = "PROCESS_PARAMETER"
    LOCATION = "LOCATION"
    DATE = "DATE"
    FAILURE_MODE = "FAILURE_MODE"
    CHEMICAL = "CHEMICAL"
    ACTION = "ACTION"

class Entity(BaseModel):
    id: str
    name: str
    entity_type: EntityType
    attributes: Dict[str, Any] = {}
    document_ids: List[str] = []

class Relationship(BaseModel):
    source_id: str
    target_id: str
    relationship_type: str
    confidence: float
    metadata: Dict[str, Any] = {}

class KnowledgeGraphData(BaseModel):
    nodes: List[Dict[str, Any]]
    edges: List[Dict[str, Any]]

