"""NEXUS IQ — Maintenance Intelligence API Routes"""
from fastapi import APIRouter, Body
from typing import Dict, Any
from app.agents.maintenance_agent import maintenance_agent
from app.agents.failure_pattern_analyzer import failure_analyzer

router = APIRouter(prefix="/api/maintenance", tags=["maintenance"])


@router.get("/equipment")
async def get_all_equipment():
    """Get all equipment with health scores."""
    return maintenance_agent.get_equipment_health()


@router.get("/equipment/{equipment_id}")
async def get_equipment(equipment_id: str):
    """Get specific equipment details."""
    res = maintenance_agent.get_equipment_health(equipment_id.upper())
    if res:
        eq = res[0]
        eq["timeline"] = maintenance_agent.get_failure_timeline(equipment_id.upper())
        eq["rca"] = maintenance_agent.generate_rca(equipment_id.upper())
        return eq
    return {"error": f"Equipment {equipment_id} not found"}


@router.post("/rca")
async def generate_rca(payload: Dict[str, Any] = Body(...)):
    """Generate Root Cause Analysis for an equipment issue."""
    equipment_id = payload.get("equipment_id", "").upper()
    incident = payload.get("incident_description", "")
    return maintenance_agent.generate_rca(equipment_id, incident)


@router.get("/recommendations")
async def get_recommendations():
    """Get prioritized maintenance recommendations."""
    return maintenance_agent.get_maintenance_recommendations()


@router.get("/timeline/{equipment_id}")
async def get_timeline(equipment_id: str):
    """Get failure/maintenance timeline for an equipment."""
    return maintenance_agent.get_failure_timeline(equipment_id.upper())


@router.get("/stats")
async def get_stats():
    """Get maintenance statistics."""
    stats = maintenance_agent.get_maintenance_stats()
    stats["failure_patterns"] = failure_analyzer.analyze_patterns()
    stats["risk_alerts"] = failure_analyzer.get_risk_alerts()
    stats["lessons_learned"] = failure_analyzer.get_lessons_learned()
    return stats

