"""NEXUS IQ — Knowledge Graph API Routes"""
from fastapi import APIRouter, Query
from typing import Optional
from app.ingestion.knowledge_graph_builder import graph_builder

router = APIRouter(prefix="/api/graph", tags=["knowledge_graph"])


@router.get("/data")
async def get_graph_data():
    """Get full graph data for visualization."""
    graph_data = graph_builder.get_graph_data()
    return graph_data.dict()


@router.get("/entity/{entity_id}")
async def get_entity(entity_id: str):
    """Get entity details with neighbors."""
    entity = graph_builder.get_entity(entity_id)
    if entity:
        return entity
    return {"error": f"Entity {entity_id} not found"}


@router.get("/neighbors/{entity_id}")
async def get_neighbors(entity_id: str, depth: int = Query(default=2, ge=1, le=4)):
    """Get entity neighbors for subgraph visualization."""
    return graph_builder.get_entity_neighbors(entity_id, depth)


@router.get("/search")
async def search_entities(q: str = Query(...), entity_type: Optional[str] = None):
    """Search entities by name or attributes."""
    return graph_builder.search_entities(q, entity_type)


@router.get("/path")
async def find_path(source: str = Query(...), target: str = Query(...)):
    """Find shortest path between two entities."""
    path = graph_builder.find_path(source, target)
    if path:
        return {"path": path, "length": len(path)}
    return {"path": [], "length": 0, "message": "No path found"}


@router.get("/stats")
async def get_graph_stats():
    """Get knowledge graph statistics."""
    return graph_builder.get_graph_stats()


@router.get("/entities/{entity_type}")
async def get_entities_by_type(entity_type: str):
    """Get all entities of a specific type."""
    return graph_builder.get_entities_by_type(entity_type.upper())

