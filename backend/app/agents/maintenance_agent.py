"""
NEXUS IQ — Maintenance Intelligence Agent
Provides equipment health monitoring, RCA, failure analysis, and predictive maintenance.
"""
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta


class MaintenanceAgent:
    """AI agent for maintenance intelligence and predictive analytics."""

    def __init__(self):
        self._equipment_db = self._build_equipment_database()
        self._recommendations = self._build_recommendations()

    def get_equipment_health(self, equipment_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get equipment health scores and status."""
        if equipment_id:
            return [eq for eq in self._equipment_db if eq["id"] == equipment_id]
        return self._equipment_db

    def generate_rca(self, equipment_id: str, incident_description: str = "") -> Dict[str, Any]:
        """Generate Root Cause Analysis for an equipment issue."""
        rca_db = {
            "P-101": {
                "equipment_id": "P-101",
                "equipment_name": "Centrifugal Pump P-101",
                "incident_summary": "Recurring bearing and mechanical seal failures — 4 incidents in 24 months",
                "root_cause": "Shaft misalignment following impeller replacement in Sep 2024. Runout exceeded 0.05mm tolerance, causing accelerated bearing and seal wear.",
                "methodology": "5-Why Analysis + Vibration Spectrum Review",
                "contributing_factors": [
                    "Alignment procedure in SOP-MNT-001 did not mandate laser alignment",
                    "Post-maintenance vibration acceptance criteria too lenient (was 5.5 mm/s, should be 3.5 mm/s)",
                    "No trending of bearing temperature to detect early degradation",
                    "Spare bearing storage conditions not climate-controlled"
                ],
                "evidence_chain": [
                    {"doc": "WO-2025-1847", "finding": "Vibration at 9.8 mm/s — DE bearing damaged"},
                    {"doc": "RCA-2025-008", "finding": "Shaft runout 0.08mm — exceeds 0.05mm limit"},
                    {"doc": "SOP-MNT-001 Rev 2", "finding": "No laser alignment requirement"},
                    {"doc": "Vibration trend data", "finding": "Progressive degradation over 3 months post-PM"}
                ],
                "corrective_actions": [
                    {"action": "Replace DE and NDE bearings", "status": "Completed", "date": "2025-11-20"},
                    {"action": "Precision laser alignment", "status": "Completed", "date": "2025-11-21"},
                    {"action": "Update SOP-MNT-001 to Rev 3 with mandatory laser alignment", "status": "Completed", "date": "2024-06-15"},
                    {"action": "Install bearing temperature RTDs", "status": "Pending", "target_date": "2026-08-01"}
                ],
                "preventive_measures": [
                    "Mandatory laser alignment for all rotating equipment post-maintenance",
                    "Tighten vibration acceptance criteria to 3.5 mm/s",
                    "Implement bearing temperature trending in DCS",
                    "Climate-controlled spare parts storage for precision components"
                ],
                "estimated_savings": "₹18 lakhs/year in avoided failures and production losses",
                "confidence": 0.94
            },
            "C-201": {
                "equipment_id": "C-201",
                "equipment_name": "Reciprocating Compressor C-201",
                "incident_summary": "High vibration trip (12.5 mm/s) in August 2025 causing 18-hour production loss",
                "root_cause": "Foundation bolt loosening combined with worn piston rings, leading to excessive unbalanced forces and structural resonance.",
                "methodology": "5-Why Analysis + Structural Dynamics Assessment",
                "contributing_factors": [
                    "Foundation bolt torque check not in PM checklist",
                    "Piston ring wear accelerated by trace moisture in H₂ feed",
                    "No online vibration monitoring at the time of incident",
                    "PM procedure based on outdated OEM manual (Rev 1 vs current Rev 4)"
                ],
                "evidence_chain": [
                    {"doc": "IR-2025-042", "finding": "Trip at 12.5 mm/s vibration — loose bolts found"},
                    {"doc": "OEM Manual Rev 4", "finding": "Foundation bolt check required every 3 months"},
                    {"doc": "WO-2026-0234", "finding": "Online monitoring installed — baseline 4.2 mm/s"}
                ],
                "corrective_actions": [
                    {"action": "Retorque foundation bolts", "status": "Completed", "date": "2025-08-14"},
                    {"action": "Replace piston rings (all 4 stages)", "status": "Completed", "date": "2025-08-16"},
                    {"action": "Install Bently Nevada 3500 monitoring", "status": "Completed", "date": "2026-02-15"},
                    {"action": "Update PM procedure to OEM Rev 4", "status": "Completed", "date": "2025-09-01"}
                ],
                "preventive_measures": [
                    "Quarterly foundation bolt torque checks",
                    "Continuous online vibration monitoring with auto-alerts",
                    "Moisture analyzer on H₂ feed to prevent accelerated wear",
                    "Implement MOC process for PM procedure updates"
                ],
                "estimated_savings": "₹32 lakhs/year (avoided trips and production loss)",
                "confidence": 0.92
            },
            "HE-301": {
                "equipment_id": "HE-301",
                "equipment_name": "Shell & Tube Heat Exchanger HE-301",
                "incident_summary": "Progressive fouling reaching 78% tube blockage, reducing heat transfer by 45%",
                "root_cause": "Crude oil quality variation (higher asphaltene content from new crude blend) combined with insufficient anti-fouling chemical dosing.",
                "methodology": "Process Data Analysis + Fouling Rate Modeling",
                "contributing_factors": [
                    "Crude blend change not communicated to operations via MOC",
                    "Anti-fouling chemical injection pump operating at 60% capacity",
                    "Cleaning interval not adjusted for heavier crude blend",
                    "No real-time fouling monitoring system"
                ],
                "evidence_chain": [
                    {"doc": "INSP-2026-015", "finding": "ΔP increased from 0.8 to 2.8 bar"},
                    {"doc": "Process data logs", "finding": "Furnace duty increase of 15%"},
                    {"doc": "Crude assay reports", "finding": "Asphaltene content increased 40%"}
                ],
                "corrective_actions": [
                    {"action": "Chemical cleaning per MOC-2026-003", "status": "Scheduled", "target_date": "2026-07-25"},
                    {"action": "Repair anti-fouling injection pump", "status": "In Progress"},
                    {"action": "Install ΔP transmitter with trending", "status": "Pending"}
                ],
                "preventive_measures": [
                    "Link crude blend changes to heat exchanger cleaning schedule via MOC",
                    "Maintain anti-fouling chemical injection at 100% design rate",
                    "Implement fouling rate prediction model",
                    "Consider online cleaning system for critical exchangers"
                ],
                "estimated_savings": "₹45 lakhs/year (fuel savings + avoided unplanned shutdown)",
                "confidence": 0.91
            }
        }

        if equipment_id in rca_db:
            return rca_db[equipment_id]

        # Generic RCA for other equipment
        return {
            "equipment_id": equipment_id,
            "equipment_name": f"Equipment {equipment_id}",
            "incident_summary": incident_description or f"Issue reported for {equipment_id}",
            "root_cause": "Further investigation required. Insufficient historical data for definitive root cause.",
            "methodology": "Preliminary Assessment",
            "contributing_factors": ["Insufficient maintenance history", "No recent inspection data"],
            "evidence_chain": [],
            "corrective_actions": [
                {"action": "Conduct detailed inspection", "status": "Recommended"}
            ],
            "preventive_measures": ["Establish baseline monitoring", "Review PM frequency"],
            "estimated_savings": "To be determined after detailed analysis",
            "confidence": 0.5
        }

    def get_maintenance_recommendations(self) -> List[Dict[str, Any]]:
        """Get prioritized maintenance recommendations."""
        return self._recommendations

    def get_failure_timeline(self, equipment_id: str) -> List[Dict[str, Any]]:
        """Get chronological failure/maintenance events."""
        timelines = {
            "P-101": [
                {"date": "2018-03-15", "event": "Commissioned", "type": "milestone", "details": "Initial installation and commissioning"},
                {"date": "2023-06-20", "event": "Mechanical Seal Replacement #1", "type": "corrective", "details": "Seal leak detected during operator rounds"},
                {"date": "2024-01-15", "event": "Preventive Maintenance", "type": "preventive", "details": "Routine PM — bearing inspection, oil change"},
                {"date": "2024-09-15", "event": "Impeller Replacement", "type": "corrective", "details": "Impeller erosion detected, new impeller installed"},
                {"date": "2024-12-10", "event": "Mechanical Seal Failure #2", "type": "failure", "details": "Seal failure post-impeller change — misalignment suspected"},
                {"date": "2025-03-10", "event": "Preventive Maintenance", "type": "preventive", "details": "Standard PM — alignment check, vibration baseline"},
                {"date": "2025-06-22", "event": "RCA — 3rd Seal Failure", "type": "failure", "details": "Root cause: shaft runout 0.08mm due to coupling misalignment"},
                {"date": "2025-11-20", "event": "Bearing Replacement", "type": "corrective", "details": "DE & NDE bearings replaced. Vibration was 9.8 mm/s"},
                {"date": "2025-11-21", "event": "Laser Alignment", "type": "corrective", "details": "Precision laser alignment performed. Runout corrected to 0.02mm"},
                {"date": "2026-08-01", "event": "Next PM Due", "type": "scheduled", "details": "Comprehensive PM with bearing temp RTD installation"}
            ],
            "C-201": [
                {"date": "2017-01-20", "event": "Commissioned", "type": "milestone", "details": "Initial installation at HGU"},
                {"date": "2022-05-15", "event": "Major Overhaul", "type": "preventive", "details": "Complete valve and piston ring replacement"},
                {"date": "2024-03-20", "event": "Suction Valve Replacement", "type": "corrective", "details": "Stage 2 suction valve failure"},
                {"date": "2025-08-12", "event": "High Vibration Trip", "type": "failure", "details": "Tripped at 12.5 mm/s. Loose foundation bolts + worn piston rings. 18hr loss"},
                {"date": "2025-08-16", "event": "Emergency Repair", "type": "corrective", "details": "Foundation bolts retorqued, piston rings replaced"},
                {"date": "2026-02-15", "event": "Vibration Monitoring Installed", "type": "improvement", "details": "Bently Nevada 3500 system — 4 proximity probes, 2 accelerometers"},
                {"date": "2026-06-05", "event": "H₂ Leak Near Miss", "type": "incident", "details": "Suction flange gasket leak. Hot bolting performed"},
                {"date": "2026-08-15", "event": "Next PM Due", "type": "scheduled", "details": "Gasket replacement + foundation inspection"}
            ],
            "HE-301": [
                {"date": "2018-03-15", "event": "Commissioned", "type": "milestone", "details": "Part of CDU preheat train"},
                {"date": "2022-09-01", "event": "Tube Bundle Cleaning", "type": "preventive", "details": "Mechanical cleaning — jetting method"},
                {"date": "2024-02-15", "event": "Tube Bundle Cleaning", "type": "preventive", "details": "Mechanical cleaning — fouling rate increasing"},
                {"date": "2025-09-10", "event": "Last Maintenance", "type": "preventive", "details": "Inspection + partial cleaning attempt"},
                {"date": "2026-01-10", "event": "Inspection — 78% Fouling", "type": "inspection", "details": "ΔP at 2.8 bar vs design 0.8 bar. Chemical cleaning recommended"},
                {"date": "2026-03-01", "event": "MOC Approved — Chemical Cleaning", "type": "milestone", "details": "Citric acid cleaning procedure approved by PSC"},
                {"date": "2026-07-25", "event": "Chemical Cleaning (Scheduled)", "type": "scheduled", "details": "Urgent — tube cleaning per MOC-2026-003"}
            ],
            "XV-501": [
                {"date": "2019-02-01", "event": "Commissioned", "type": "milestone", "details": "ESD valve on flare header"},
                {"date": "2023-06-15", "event": "Partial Stroke Test", "type": "preventive", "details": "PST passed — stroke time 1.8s"},
                {"date": "2024-06-20", "event": "Partial Stroke Test", "type": "preventive", "details": "PST passed — stroke time 2.1s (marginal)"},
                {"date": "2025-12-10", "event": "Audit Finding — Stroke Time", "type": "failure", "details": "Stroke time 3.2s — exceeds 2.0s target. Actuator degradation suspected"},
                {"date": "2026-09-01", "event": "Actuator Overhaul (Scheduled)", "type": "scheduled", "details": "Diaphragm replacement + spring calibration"}
            ]
        }

        return timelines.get(equipment_id, [
            {"date": "N/A", "event": "No timeline data available", "type": "info",
             "details": f"No maintenance history found for {equipment_id}"}
        ])

    def get_maintenance_stats(self) -> Dict[str, Any]:
        """Get overall maintenance statistics."""
        return {
            "total_equipment": len(self._equipment_db),
            "critical_count": sum(1 for eq in self._equipment_db if eq["status"] == "Critical"),
            "warning_count": sum(1 for eq in self._equipment_db if eq["status"] == "Warning"),
            "operational_count": sum(1 for eq in self._equipment_db if eq["status"] == "Operational"),
            "avg_health_score": round(sum(eq["health_score"] for eq in self._equipment_db) / len(self._equipment_db)),
            "overdue_pm_count": 2,
            "pending_recommendations": len(self._recommendations),
            "unplanned_downtime_ytd_hours": 38,
            "mtbf_average_hours": 9200,
            "maintenance_cost_ytd_lakhs": 142.5,
            "production_loss_ytd_lakhs": 73.5,
        }

    def _build_equipment_database(self) -> List[Dict[str, Any]]:
        """Build comprehensive equipment database."""
        return [
            {
                "id": "P-101", "name": "Centrifugal Pump P-101",
                "type": "Centrifugal Pump", "manufacturer": "Kirloskar Brothers Ltd",
                "location": "Crude Distillation Unit (CDU)", "criticality": "High",
                "health_score": 62, "status": "Warning",
                "last_maintenance": "2025-11-20", "next_maintenance": "2026-08-01",
                "failure_count": 4, "mtbf_hours": 8760,
                "risk_factors": ["Recurring bearing failures", "Seal life below target"],
                "health_trend": [85, 80, 72, 65, 62]
            },
            {
                "id": "P-102", "name": "Booster Pump P-102",
                "type": "Reciprocating Pump", "manufacturer": "WPIL Ltd",
                "location": "Naphtha Hydrotreater (NHT)", "criticality": "Medium",
                "health_score": 85, "status": "Operational",
                "last_maintenance": "2026-05-10", "next_maintenance": "2026-11-10",
                "failure_count": 1, "mtbf_hours": 15000,
                "risk_factors": [],
                "health_trend": [88, 87, 86, 85, 85]
            },
            {
                "id": "C-201", "name": "Reciprocating Compressor C-201",
                "type": "Reciprocating Compressor", "manufacturer": "Ingersoll Rand India",
                "location": "Hydrogen Generation Unit (HGU)", "criticality": "Critical",
                "health_score": 71, "status": "Warning",
                "last_maintenance": "2026-02-15", "next_maintenance": "2026-08-15",
                "failure_count": 6, "mtbf_hours": 6500,
                "risk_factors": ["Vibration above alert threshold", "H₂ service — leak risk"],
                "health_trend": [78, 65, 55, 68, 71]
            },
            {
                "id": "HE-301", "name": "Shell & Tube Heat Exchanger HE-301",
                "type": "Heat Exchanger", "manufacturer": "Godrej Process Equipment",
                "location": "Crude Distillation Unit (CDU)", "criticality": "High",
                "health_score": 38, "status": "Critical",
                "last_maintenance": "2025-09-10", "next_maintenance": "2026-07-25",
                "failure_count": 3, "mtbf_hours": 12000,
                "risk_factors": ["78% tube fouling", "ΔP approaching design limit", "Chemical cleaning overdue"],
                "health_trend": [82, 70, 58, 45, 38]
            },
            {
                "id": "V-401", "name": "Atmospheric Column V-401",
                "type": "Distillation Column", "manufacturer": "L&T Heavy Engineering",
                "location": "Crude Distillation Unit (CDU)", "criticality": "Critical",
                "health_score": 91, "status": "Operational",
                "last_maintenance": "2026-01-15", "next_maintenance": "2027-01-15",
                "failure_count": 0, "mtbf_hours": 35000,
                "risk_factors": ["Minor tray corrosion in naphtha draw zone"],
                "health_trend": [92, 91, 91, 91, 91]
            },
            {
                "id": "XV-501", "name": "Emergency Shutdown Valve XV-501",
                "type": "Control Valve (ESD)", "manufacturer": "Emerson (Fisher)",
                "location": "Flare Header System", "criticality": "Critical",
                "health_score": 55, "status": "Warning",
                "last_maintenance": "2026-03-01", "next_maintenance": "2026-09-01",
                "failure_count": 2, "mtbf_hours": 18000,
                "risk_factors": ["Stroke time degraded (3.2s vs 2.0s target)", "Safety-critical function"],
                "health_trend": [90, 82, 72, 60, 55]
            },
            {
                "id": "TK-601", "name": "Crude Oil Storage Tank TK-601",
                "type": "Floating Roof Storage Tank", "manufacturer": "BHEL",
                "location": "Tank Farm Area", "criticality": "High",
                "health_score": 78, "status": "Operational",
                "last_maintenance": "2026-04-20", "next_maintenance": "2027-04-20",
                "failure_count": 0, "mtbf_hours": 50000,
                "risk_factors": ["12mm differential settlement — monitor"],
                "health_trend": [80, 79, 78, 78, 78]
            },
            {
                "id": "FN-701", "name": "Air Fin Cooler FN-701",
                "type": "Air Fin Cooler", "manufacturer": "GEI Industrial Systems",
                "location": "Naphtha Hydrotreater (NHT)", "criticality": "Medium",
                "health_score": 82, "status": "Operational",
                "last_maintenance": "2026-03-15", "next_maintenance": "2026-09-15",
                "failure_count": 1, "mtbf_hours": 20000,
                "risk_factors": [],
                "health_trend": [85, 84, 83, 82, 82]
            }
        ]

    def _build_recommendations(self) -> List[Dict[str, Any]]:
        """Build prioritized maintenance recommendations."""
        return [
            {
                "id": "REC-001", "equipment_id": "HE-301", "equipment_name": "Heat Exchanger HE-301",
                "task": "Chemical cleaning of tube bundle (citric acid method per MOC-2026-003)",
                "priority": "Critical", "urgency": "Immediate",
                "reason": "78% fouling, ΔP at 2.8 bar (alarm: 3.5 bar). Risk of unplanned shutdown.",
                "estimated_duration": "48 hours", "estimated_cost_inr": 450000,
                "production_impact": "CDU rate reduction required during cleaning",
                "due_date": "2026-07-25"
            },
            {
                "id": "REC-002", "equipment_id": "XV-501", "equipment_name": "ESD Valve XV-501",
                "task": "Actuator overhaul — diaphragm replacement and spring calibration",
                "priority": "Critical", "urgency": "Within 30 days",
                "reason": "Stroke time 3.2s (target: 2.0s). Safety-critical function — OISD audit finding.",
                "estimated_duration": "8 hours", "estimated_cost_inr": 180000,
                "production_impact": "Requires ESD system bypass — night shift preferred",
                "due_date": "2026-09-01"
            },
            {
                "id": "REC-003", "equipment_id": "P-101", "equipment_name": "Centrifugal Pump P-101",
                "task": "Comprehensive PM with bearing temperature RTD installation",
                "priority": "High", "urgency": "Within 45 days",
                "reason": "MTBF below target (8760 vs 12000 hrs). Bearing temp monitoring will enable predictive alerts.",
                "estimated_duration": "16 hours", "estimated_cost_inr": 320000,
                "production_impact": "Standby pump available — no production impact",
                "due_date": "2026-08-01"
            },
            {
                "id": "REC-004", "equipment_id": "C-201", "equipment_name": "Compressor C-201",
                "task": "Gasket replacement on suction flange + foundation bolt inspection",
                "priority": "High", "urgency": "Next opportunity shutdown",
                "reason": "Near-miss H₂ leak in June 2026. Current vibration at 8.2 mm/s (alert: 7.1).",
                "estimated_duration": "12 hours", "estimated_cost_inr": 250000,
                "production_impact": "Requires H₂ plant shutdown",
                "due_date": "2026-08-15"
            },
            {
                "id": "REC-005", "equipment_id": "TK-601", "equipment_name": "Storage Tank TK-601",
                "task": "Settlement monitoring survey + seal condition re-check",
                "priority": "Medium", "urgency": "Within 90 days",
                "reason": "12mm differential settlement — needs quarterly monitoring to detect progression.",
                "estimated_duration": "4 hours", "estimated_cost_inr": 50000,
                "production_impact": "None — external survey",
                "due_date": "2026-10-20"
            },
            {
                "id": "REC-006", "equipment_id": "V-401", "equipment_name": "Atmospheric Column V-401",
                "task": "Corrosion coupon analysis for naphtha draw zone (Trays 3-7)",
                "priority": "Low", "urgency": "During next turnaround",
                "reason": "Minor corrosion detected during Jan 2026 inspection. Monitor corrosion rate.",
                "estimated_duration": "2 hours", "estimated_cost_inr": 15000,
                "production_impact": "None — sample already installed",
                "due_date": "2027-01-15"
            }
        ]


# Global singleton
maintenance_agent = MaintenanceAgent()
