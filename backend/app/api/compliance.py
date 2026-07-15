"""NEXUS IQ — Compliance Intelligence API Routes"""
from fastapi import APIRouter
from app.agents.compliance_agent import compliance_agent

router = APIRouter(prefix="/api/compliance", tags=["compliance"])


@router.get("/report")
async def get_compliance_report():
    """Get full compliance report."""
    report = compliance_agent.check_compliance()
    return report.dict()


@router.get("/gaps")
async def get_compliance_gaps():
    """Get all compliance gaps."""
    gaps = compliance_agent.get_compliance_gaps()
    return [g.dict() for g in gaps]


@router.get("/rules")
async def get_rules():
    """Get all regulatory rules."""
    rules = compliance_agent.get_rules()
    return [r.dict() for r in rules]


@router.get("/audit-package/{regulation}")
async def get_audit_package(regulation: str):
    """Generate audit evidence package."""
    return compliance_agent.generate_audit_package(regulation)


@router.get("/stats")
async def get_compliance_stats():
    """Get compliance statistics."""
    return compliance_agent.get_compliance_stats()

