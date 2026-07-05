"""NEXUS IQ — Dashboard API Routes"""
from fastapi import APIRouter
from app.agents.maintenance_agent import maintenance_agent
from app.agents.compliance_agent import compliance_agent
from app.ingestion.knowledge_graph_builder import graph_builder

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/overview")
async def get_overview():
    """Get comprehensive dashboard overview with all metrics."""
    graph_stats = graph_builder.get_graph_stats()
    compliance_stats = compliance_agent.get_compliance_stats()
    maint_stats = maintenance_agent.get_maintenance_stats()
    equipment = maintenance_agent.get_equipment_health()

    return {
        "metrics": {
            "total_documents": 15,
            "total_entities": graph_stats.get("total_nodes", 0),
            "total_relationships": graph_stats.get("total_edges", 0),
            "compliance_score": compliance_stats.get("overall_score", 0),
            "avg_equipment_health": maint_stats.get("avg_health_score", 0),
            "active_alerts": maint_stats.get("critical_count", 0) + maint_stats.get("warning_count", 0) + compliance_stats.get("critical_gaps", 0),
        },
        "equipment_health": {
            "critical": maint_stats.get("critical_count", 0),
            "warning": maint_stats.get("warning_count", 0),
            "operational": maint_stats.get("operational_count", 0),
            "total": maint_stats.get("total_equipment", 0),
        },
        "entity_distribution": [
            {"name": "Equipment", "value": graph_stats.get("EQUIPMENT", 0), "color": "#00d4ff"},
            {"name": "Personnel", "value": graph_stats.get("PERSONNEL", 0), "color": "#10b981"},
            {"name": "Regulations", "value": graph_stats.get("REGULATION", 0), "color": "#f59e0b"},
            {"name": "Parameters", "value": graph_stats.get("PROCESS_PARAMETER", 0), "color": "#7c3aed"},
            {"name": "Failure Modes", "value": graph_stats.get("FAILURE_MODE", 0), "color": "#ef4444"},
            {"name": "Locations", "value": graph_stats.get("LOCATION", 0), "color": "#06b6d4"},
            {"name": "Chemicals", "value": graph_stats.get("CHEMICAL", 0), "color": "#f97316"},
        ],
        "equipment_scores": [
            {"name": eq["id"], "score": eq["health_score"], "status": eq["status"]}
            for eq in equipment
        ],
        "compliance_trend": [
            {"month": "Jan", "score": 70},
            {"month": "Feb", "score": 72},
            {"month": "Mar", "score": 74},
            {"month": "Apr", "score": 76},
            {"month": "May", "score": 78},
            {"month": "Jun", "score": 79},
            {"month": "Jul", "score": 81},
        ],
        "ingestion_timeline": [
            {"month": "Jan", "documents": 3},
            {"month": "Feb", "documents": 2},
            {"month": "Mar", "documents": 4},
            {"month": "Apr", "documents": 3},
            {"month": "May", "documents": 1},
            {"month": "Jun", "documents": 2},
            {"month": "Jul", "documents": 5},
        ],
        "recent_activity": [
            {"action": "Document Ingested", "target": "Near-Miss Report: H₂ Leak at HGU", "time": "2 hours ago", "type": "document"},
            {"action": "Compliance Alert", "target": "OISD-116 Foam System Test Overdue", "time": "5 hours ago", "type": "alert"},
            {"action": "RCA Generated", "target": "P-101 Bearing Failure Analysis", "time": "1 day ago", "type": "rca"},
            {"action": "Inspection Completed", "target": "HE-301 Annual Inspection", "time": "2 days ago", "type": "inspection"},
            {"action": "Maintenance Scheduled", "target": "XV-501 Actuator Overhaul", "time": "3 days ago", "type": "maintenance"},
            {"action": "Knowledge Graph Updated", "target": "15 new entity relationships added", "time": "4 days ago", "type": "graph"},
        ],
        "top_queried_topics": [
            {"topic": "Pump P-101 Maintenance", "count": 24},
            {"topic": "OISD-116 Compliance", "count": 18},
            {"topic": "Heat Exchanger Fouling", "count": 15},
            {"topic": "Compressor Vibration", "count": 12},
            {"topic": "Safety Incidents", "count": 9},
        ],
        "quick_stats": {
            "unplanned_downtime_ytd": f"{maint_stats.get('unplanned_downtime_ytd_hours', 0)} hrs",
            "maintenance_cost_ytd": f"₹{maint_stats.get('maintenance_cost_ytd_lakhs', 0)} L",
            "production_loss_ytd": f"₹{maint_stats.get('production_loss_ytd_lakhs', 0)} L",
            "pending_recommendations": maint_stats.get("pending_recommendations", 0),
        }
    }


