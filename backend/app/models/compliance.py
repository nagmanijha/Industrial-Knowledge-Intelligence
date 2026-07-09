from pydantic import BaseModel
from typing import List, Optional

class ComplianceRule(BaseModel):
    id: str
    regulation_name: str
    section: str
    requirement_text: str
    category: str
    severity: str

class ComplianceGap(BaseModel):
    rule_id: str
    regulation: str
    gap_description: str
    severity: str
    affected_equipment: List[str]
    recommendation: str
    evidence_docs: List[str]

class ComplianceReport(BaseModel):
    overall_score: int
    gaps: List[ComplianceGap]
    compliant_count: int
    total_rules: int
    last_audit_date: str

