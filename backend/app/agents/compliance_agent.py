"""
NEXUS IQ — Compliance Intelligence Agent
Maps Indian regulatory requirements against procedures and identifies gaps.
"""
from typing import List, Dict, Any, Optional
from app.models.compliance import ComplianceReport, ComplianceGap, ComplianceRule


class ComplianceAgent:
    """AI agent for regulatory compliance monitoring and gap analysis."""

    def __init__(self):
        self._rules = self._build_rules_database()
        self._gaps = self._build_gaps_database()

    def check_compliance(self) -> ComplianceReport:
        """Run full compliance check and return report."""
        gaps = self.get_compliance_gaps()
        total = len(self._rules)
        gap_count = len(gaps)
        compliant_count = total - gap_count
        score = round((compliant_count / total) * 100) if total > 0 else 0

        return ComplianceReport(
            overall_score=score,
            gaps=gaps,
            compliant_count=compliant_count,
            total_rules=total,
            last_audit_date="2025-12-10"
        )

    def get_compliance_gaps(self) -> List[ComplianceGap]:
        """Get all identified compliance gaps."""
        return self._gaps

    def get_rules(self) -> List[ComplianceRule]:
        """Get all regulatory rules being tracked."""
        return self._rules

    def get_compliance_stats(self) -> Dict[str, Any]:
        """Get compliance statistics by regulation."""
        regulation_scores = {
            "OISD-116": {"name": "Fire Protection Facilities", "score": 78, "gaps": 4, "total_rules": 8, "status": "Partial"},
            "OISD-118": {"name": "Layout & Spacing", "score": 95, "gaps": 1, "total_rules": 5, "status": "Compliant"},
            "OISD-192": {"name": "Safety Audit", "score": 88, "gaps": 1, "total_rules": 4, "status": "Compliant"},
            "PESO": {"name": "Pressure Vessel & Petroleum Rules", "score": 72, "gaps": 2, "total_rules": 4, "status": "Partial"},
            "Factory Act": {"name": "Factories Act 1948", "score": 82, "gaps": 3, "total_rules": 6, "status": "Partial"},
            "BIS/IS": {"name": "Bureau of Indian Standards", "score": 100, "gaps": 0, "total_rules": 2, "status": "Compliant"},
            "CPCB": {"name": "Environmental Norms", "score": 90, "gaps": 1, "total_rules": 3, "status": "Compliant"},
        }

        total_rules = sum(r["total_rules"] for r in regulation_scores.values())
        total_gaps = sum(r["gaps"] for r in regulation_scores.values())
        critical_gaps = sum(1 for g in self._gaps if g.severity == "CRITICAL")
        high_gaps = sum(1 for g in self._gaps if g.severity == "HIGH")

        return {
            "overall_score": round(((total_rules - total_gaps) / total_rules) * 100),
            "total_rules": total_rules,
            "compliant_count": total_rules - total_gaps,
            "total_gaps": total_gaps,
            "critical_gaps": critical_gaps,
            "high_gaps": high_gaps,
            "medium_gaps": total_gaps - critical_gaps - high_gaps,
            "regulations": regulation_scores,
            "last_audit": "2025-12-10",
            "next_audit": "2026-12-10",
            "audit_readiness": 75,
        }

    def generate_audit_package(self, regulation: str) -> Dict[str, Any]:
        """Generate audit evidence package for a specific regulation."""
        packages = {
            "OISD-116": {
                "regulation": "OISD Standard 116 — Fire Protection Facilities for Petroleum Refineries",
                "audit_date": "2025-12-10",
                "auditor": "M/s Safety Systems India (External)",
                "overall_score": "78%",
                "sections_covered": [
                    {"section": "7.1", "title": "Fire Water System", "status": "Partial", "findings": "West header pressure below 7 kg/cm²"},
                    {"section": "7.2", "title": "Foam System", "status": "Non-Compliant", "findings": "Tank farm foam system test overdue by 3 months"},
                    {"section": "8.1", "title": "Fire Detection & Alarm", "status": "Partial", "findings": "Battery backup duration insufficient"},
                    {"section": "9.1", "title": "Fire Fighting Equipment", "status": "Compliant", "findings": "All portable extinguishers within test validity"},
                ],
                "evidence_documents": [
                    "DOC-013: OISD-116 Compliance Matrix",
                    "DOC-009: PSM Audit Report 2025",
                    "Fire Water Pump Test Records (Monthly)",
                    "Fire Alarm Panel Inspection Log",
                    "Portable Extinguisher Inspection Certificates"
                ],
                "corrective_action_plan": [
                    {"action": "Conduct foam system functionality test", "owner": "Amit Patel", "due_date": "2026-07-30", "status": "Overdue"},
                    {"action": "Investigate west header pressure drop", "owner": "Priya Sharma", "due_date": "2026-08-05", "status": "In Progress"},
                    {"action": "Replace fire alarm battery bank", "owner": "Deepak Verma", "due_date": "2026-08-15", "status": "Planned"}
                ]
            }
        }

        reg_key = regulation.upper().replace(" ", "-")
        for key in packages:
            if key in reg_key or reg_key in key:
                return packages[key]

        return {
            "regulation": regulation,
            "status": "Audit package generation in progress",
            "message": f"Comprehensive audit evidence for {regulation} will be compiled from the knowledge base.",
            "evidence_documents": ["Documents being identified..."],
            "estimated_completion": "2 hours"
        }

    def _build_rules_database(self) -> List[ComplianceRule]:
        """Build Indian regulatory rules database."""
        return [
            # OISD-116 Rules
            ComplianceRule(id="OISD-116-7.1", regulation_name="OISD-116", section="7.1",
                           requirement_text="Fire water system shall maintain minimum 7 kg/cm² pressure at remotest hydrant during maximum demand",
                           category="Fire Safety", severity="CRITICAL"),
            ComplianceRule(id="OISD-116-7.2", regulation_name="OISD-116", section="7.2",
                           requirement_text="Foam systems for floating roof tanks shall be tested semi-annually",
                           category="Fire Safety", severity="CRITICAL"),
            ComplianceRule(id="OISD-116-7.3", regulation_name="OISD-116", section="7.3",
                           requirement_text="Fire water storage capacity shall be adequate for minimum 4 hours of fire fighting",
                           category="Fire Safety", severity="HIGH"),
            ComplianceRule(id="OISD-116-8.1", regulation_name="OISD-116", section="8.1",
                           requirement_text="Fire detection and alarm system shall have minimum 8 hours battery backup",
                           category="Fire Safety", severity="HIGH"),
            ComplianceRule(id="OISD-116-8.2", regulation_name="OISD-116", section="8.2",
                           requirement_text="All fire alarm loops shall be tested monthly",
                           category="Fire Safety", severity="MEDIUM"),
            ComplianceRule(id="OISD-116-9.1", regulation_name="OISD-116", section="9.1",
                           requirement_text="Fire hydrants shall be maintained free from corrosion and tested annually",
                           category="Fire Safety", severity="HIGH"),
            ComplianceRule(id="OISD-116-9.2", regulation_name="OISD-116", section="9.2",
                           requirement_text="Fire water pumps shall be test-run monthly (both diesel and electric)",
                           category="Fire Safety", severity="CRITICAL"),
            ComplianceRule(id="OISD-116-10.1", regulation_name="OISD-116", section="10.1",
                           requirement_text="Deluge systems for critical equipment shall be tested quarterly",
                           category="Fire Safety", severity="HIGH"),

            # OISD-118 Rules
            ComplianceRule(id="OISD-118-4.1", regulation_name="OISD-118", section="4.1",
                           requirement_text="Minimum inter-unit distances shall comply with OISD-118 Table 1",
                           category="Layout", severity="HIGH"),
            ComplianceRule(id="OISD-118-5.1", regulation_name="OISD-118", section="5.1",
                           requirement_text="Fire breaks and access roads shall be maintained clear at all times",
                           category="Layout", severity="MEDIUM"),
            ComplianceRule(id="OISD-118-5.2", regulation_name="OISD-118", section="5.2",
                           requirement_text="Emergency vehicle access shall not be obstructed",
                           category="Layout", severity="HIGH"),
            ComplianceRule(id="OISD-118-6.1", regulation_name="OISD-118", section="6.1",
                           requirement_text="Tank farm dyke walls shall be maintained per design specifications",
                           category="Layout", severity="CRITICAL"),
            ComplianceRule(id="OISD-118-6.2", regulation_name="OISD-118", section="6.2",
                           requirement_text="Dyke area drainage valves shall be kept locked closed",
                           category="Layout", severity="MEDIUM"),

            # OISD-192
            ComplianceRule(id="OISD-192-3.1", regulation_name="OISD-192", section="3.1",
                           requirement_text="Annual internal safety audit shall be conducted",
                           category="Safety Audit", severity="HIGH"),
            ComplianceRule(id="OISD-192-4.1", regulation_name="OISD-192", section="4.1",
                           requirement_text="External safety audit every 2 years by approved auditor",
                           category="Safety Audit", severity="HIGH"),
            ComplianceRule(id="OISD-192-5.1", regulation_name="OISD-192", section="5.1",
                           requirement_text="Audit action items shall be closed within specified timelines",
                           category="Safety Audit", severity="MEDIUM"),
            ComplianceRule(id="OISD-192-6.1", regulation_name="OISD-192", section="6.1",
                           requirement_text="SIF/SIL studies shall be conducted for safety-critical loops",
                           category="Safety Audit", severity="CRITICAL"),

            # PESO Rules
            ComplianceRule(id="PESO-SMPV-1", regulation_name="PESO", section="SMPV Rule 15",
                           requirement_text="All pressure vessels shall have valid PESO registration",
                           category="Pressure Vessel", severity="CRITICAL"),
            ComplianceRule(id="PESO-SMPV-2", regulation_name="PESO", section="SMPV Rule 17",
                           requirement_text="Hydraulic test shall be conducted at specified intervals",
                           category="Pressure Vessel", severity="HIGH"),
            ComplianceRule(id="PESO-PETRO-1", regulation_name="PESO", section="Petroleum Rules 2002",
                           requirement_text="Petroleum storage license shall be renewed before expiry",
                           category="Storage", severity="CRITICAL"),
            ComplianceRule(id="PESO-PETRO-2", regulation_name="PESO", section="Petroleum Rules 2002",
                           requirement_text="Tank inspection records shall be maintained and available for PESO inspection",
                           category="Storage", severity="HIGH"),

            # Factory Act
            ComplianceRule(id="FA-7A", regulation_name="Factory Act", section="Section 7A",
                           requirement_text="Occupier shall ensure health and safety of all workers",
                           category="Worker Safety", severity="CRITICAL"),
            ComplianceRule(id="FA-14", regulation_name="Factory Act", section="Section 14",
                           requirement_text="Effective measures for dust and fume extraction",
                           category="Worker Health", severity="HIGH"),
            ComplianceRule(id="FA-36", regulation_name="Factory Act", section="Section 36",
                           requirement_text="Adequate fire precautions and fire drills at prescribed intervals",
                           category="Fire Safety", severity="HIGH"),
            ComplianceRule(id="FA-38", regulation_name="Factory Act", section="Section 38",
                           requirement_text="Precautions for workers handling dangerous fumes",
                           category="Chemical Safety", severity="CRITICAL"),
            ComplianceRule(id="FA-40B", regulation_name="Factory Act", section="Section 40B",
                           requirement_text="Safety Committee shall be constituted and meet at prescribed intervals",
                           category="Safety Management", severity="MEDIUM"),
            ComplianceRule(id="FA-41A", regulation_name="Factory Act", section="Section 41A",
                           requirement_text="Site safety committee annual report to be submitted to Chief Inspector",
                           category="Reporting", severity="HIGH"),

            # BIS
            ComplianceRule(id="IS-2062", regulation_name="BIS", section="IS 2062:2011",
                           requirement_text="Structural steel used shall conform to IS 2062 specifications",
                           category="Material", severity="HIGH"),
            ComplianceRule(id="IS-803", regulation_name="BIS", section="IS 803:1976",
                           requirement_text="Alloy steel forgings for pressure vessels per IS 803",
                           category="Material", severity="HIGH"),

            # CPCB
            ComplianceRule(id="CPCB-1", regulation_name="CPCB", section="Emission Standards",
                           requirement_text="Stack emissions shall not exceed prescribed CPCB limits for refineries",
                           category="Environmental", severity="HIGH"),
            ComplianceRule(id="CPCB-2", regulation_name="CPCB", section="Effluent Standards",
                           requirement_text="Treated effluent quality shall meet CPCB discharge norms",
                           category="Environmental", severity="HIGH"),
            ComplianceRule(id="CPCB-3", regulation_name="CPCB", section="Consent to Operate",
                           requirement_text="Valid Consent to Operate from SPCB shall be maintained",
                           category="Environmental", severity="CRITICAL"),
        ]

    def _build_gaps_database(self) -> List[ComplianceGap]:
        """Build compliance gaps based on current status."""
        return [
            ComplianceGap(
                rule_id="OISD-116-7.1", regulation="OISD-116",
                gap_description="Fire water ring main pressure at west header reads 5.8 kg/cm² — below required 7 kg/cm²",
                severity="CRITICAL",
                affected_equipment=["Fire Water Ring Main", "West Header", "TK-601"],
                recommendation="Investigate isolation valve status on west header. Check jockey pump operation. Consider installing booster pump.",
                evidence_docs=["DOC-013"]
            ),
            ComplianceGap(
                rule_id="OISD-116-7.2", regulation="OISD-116",
                gap_description="Foam system for Tank Farm (TK-601) last tested 9 months ago — exceeds 6-month requirement",
                severity="CRITICAL",
                affected_equipment=["TK-601", "Foam System"],
                recommendation="Conduct foam system functionality test immediately. Schedule bi-annual testing in PM calendar.",
                evidence_docs=["DOC-013"]
            ),
            ComplianceGap(
                rule_id="OISD-116-8.1", regulation="OISD-116",
                gap_description="Fire alarm system battery backup duration measured at 3.5 hours — below 8-hour requirement",
                severity="HIGH",
                affected_equipment=["Fire Alarm Panel", "Control Room"],
                recommendation="Replace battery bank. Verify UPS charging system functionality.",
                evidence_docs=["DOC-013"]
            ),
            ComplianceGap(
                rule_id="OISD-116-9.1", regulation="OISD-116",
                gap_description="Two fire hydrants in NHT area found with significant corrosion — may not operate under pressure",
                severity="HIGH",
                affected_equipment=["FH-NHT-03", "FH-NHT-07"],
                recommendation="Replace corroded hydrants. Add hydrant inspection to quarterly PM checklist.",
                evidence_docs=["DOC-013"]
            ),
            ComplianceGap(
                rule_id="OISD-118-5.1", regulation="OISD-118",
                gap_description="Temporary storage of maintenance materials partially blocking fire break near HGU",
                severity="MEDIUM",
                affected_equipment=["HGU Access Road"],
                recommendation="Relocate materials to designated laydown area. Issue advisory to maintenance team.",
                evidence_docs=["DOC-009"]
            ),
            ComplianceGap(
                rule_id="OISD-192-5.1", regulation="OISD-192",
                gap_description="2 of 8 audit action items from Dec 2025 safety audit still open beyond target date",
                severity="MEDIUM",
                affected_equipment=["XV-501", "P&ID updates"],
                recommendation="Escalate open items. XV-501 actuator overhaul scheduled. P&ID update in progress.",
                evidence_docs=["DOC-009"]
            ),
            ComplianceGap(
                rule_id="PESO-SMPV-2", regulation="PESO",
                gap_description="Hydraulic test for V-401 relief valve (PSV-4001) overdue by 2 months",
                severity="HIGH",
                affected_equipment=["V-401", "PSV-4001"],
                recommendation="Schedule relief valve testing during next opportunity. Coordinate with PESO inspector.",
                evidence_docs=[]
            ),
            ComplianceGap(
                rule_id="PESO-PETRO-1", regulation="PESO",
                gap_description="Petroleum storage license renewal application submitted but approval pending for 45 days",
                severity="HIGH",
                affected_equipment=["TK-601", "Tank Farm"],
                recommendation="Follow up with PESO office. Keep acknowledgment receipt as interim evidence.",
                evidence_docs=[]
            ),
            ComplianceGap(
                rule_id="FA-14", regulation="Factory Act",
                gap_description="Stack emission monitoring records for Q1 2026 incomplete — 2 of 4 monthly readings missing",
                severity="HIGH",
                affected_equipment=["CDU Stack", "FCC Stack"],
                recommendation="Complete Q1 monitoring and submit amended records to Factory Inspector.",
                evidence_docs=["DOC-015"]
            ),
            ComplianceGap(
                rule_id="FA-36", regulation="Factory Act",
                gap_description="Fire drill frequency below requirement — night shift drill not conducted in Q1 2026",
                severity="MEDIUM",
                affected_equipment=["Plant-wide"],
                recommendation="Schedule dedicated night shift fire drill. Document attendance and assembly time.",
                evidence_docs=["DOC-015"]
            ),
            ComplianceGap(
                rule_id="FA-40B", regulation="Factory Act",
                gap_description="Safety Committee meeting minutes for February 2026 not uploaded to compliance system",
                severity="LOW",
                affected_equipment=[],
                recommendation="Upload meeting minutes. Set up auto-reminder for monthly uploads.",
                evidence_docs=[]
            ),
            ComplianceGap(
                rule_id="CPCB-1", regulation="CPCB",
                gap_description="One stack emission reading in March exceeded SO₂ limit by 5% — corrective action taken but not documented",
                severity="MEDIUM",
                affected_equipment=["FCC Stack"],
                recommendation="Document corrective action (feed quality adjustment). File deviation report with SPCB.",
                evidence_docs=[]
            ),
        ]


# Global singleton
compliance_agent = ComplianceAgent()

