"""
NEXUS IQ — Failure Pattern Analyzer
Identifies systemic failure patterns, lessons learned, and proactive risk alerts.
"""
from typing import List, Dict, Any


class FailurePatternAnalyzer:
    """Analyzes failure patterns across equipment and generates insights."""

    def analyze_patterns(self) -> List[Dict[str, Any]]:
        """Identify recurring failure patterns across the plant."""
        return [
            {
                "id": "FP-001",
                "pattern": "Rotating Equipment Bearing Degradation",
                "frequency": 7,
                "period": "24 months",
                "affected_equipment": ["P-101", "C-201", "P-102"],
                "common_causes": ["Misalignment post-maintenance", "Inadequate lubrication", "Overloading"],
                "correlation": "4 of 7 failures occurred within 30 days of a maintenance intervention — indicates maintenance-induced failure pattern",
                "trend": "Increasing",
                "severity": "High",
                "estimated_annual_cost": "₹42 lakhs"
            },
            {
                "id": "FP-002",
                "pattern": "Heat Exchanger Fouling Acceleration",
                "frequency": 4,
                "period": "18 months",
                "affected_equipment": ["HE-301", "HE-302"],
                "common_causes": ["Crude quality variation", "Insufficient anti-fouling dosing", "Low velocity zones"],
                "correlation": "Fouling rate increased 60% after crude blend change in Q3 2025 — no corresponding adjustment in cleaning schedule",
                "trend": "Increasing",
                "severity": "Critical",
                "estimated_annual_cost": "₹58 lakhs (fuel + cleaning + production loss)"
            },
            {
                "id": "FP-003",
                "pattern": "Safety Valve / ESD Valve Degradation",
                "frequency": 3,
                "period": "12 months",
                "affected_equipment": ["XV-501", "PSV-4001"],
                "common_causes": ["Diaphragm aging", "Spring fatigue", "Process deposit buildup"],
                "correlation": "All ESD valves in hydrogen/hot service show faster degradation vs design life assumptions",
                "trend": "Stable",
                "severity": "Critical",
                "estimated_annual_cost": "₹15 lakhs (but safety risk is primary concern)"
            },
            {
                "id": "FP-004",
                "pattern": "Flange Gasket Integrity Issues",
                "frequency": 3,
                "period": "12 months",
                "affected_equipment": ["C-201", "HE-301 piping"],
                "common_causes": ["Thermal cycling", "Bolt relaxation", "Gasket material incompatibility"],
                "correlation": "Near-miss H₂ leak in June 2026 linked to this pattern. 2 of 3 incidents in H₂ service.",
                "trend": "Emerging",
                "severity": "High",
                "estimated_annual_cost": "₹8 lakhs (but potential catastrophic consequence)"
            },
            {
                "id": "FP-005",
                "pattern": "Corrosion Under Insulation (CUI)",
                "frequency": 5,
                "period": "36 months",
                "affected_equipment": ["Piping in CDU", "V-401 nozzles", "TK-601 shell"],
                "common_causes": ["Monsoon season moisture ingress", "Damaged insulation cladding", "Operating temperature 50-175°C range"],
                "correlation": "80% of CUI findings occur in equipment operating between 60-120°C — consistent with industry CUI risk zone",
                "trend": "Stable",
                "severity": "Medium",
                "estimated_annual_cost": "₹22 lakhs (inspection + repair)"
            },
        ]

    def get_lessons_learned(self) -> List[Dict[str, Any]]:
        """Get lessons learned from past incidents."""
        return [
            {
                "id": "LL-001",
                "title": "Post-Maintenance Alignment is Critical for Rotating Equipment Reliability",
                "source_incident": "P-101 recurring bearing/seal failures (2024-2025)",
                "key_finding": "Shaft misalignment following impeller replacement caused 4 bearing and 3 seal failures over 18 months, costing ₹18 lakhs in repairs and production loss.",
                "lesson": "Precision laser alignment must be mandatory after ANY rotating equipment maintenance — dial indicator alignment is insufficient for critical pumps.",
                "actions_taken": "SOP-MNT-001 updated to Rev 3 mandating laser alignment. Training conducted for 12 maintenance technicians.",
                "applicability": "All centrifugal pumps, compressors, and turbines across the plant",
                "date": "2025-06-22"
            },
            {
                "id": "LL-002",
                "title": "Foundation Integrity Must Be Part of Reciprocating Machinery PM",
                "source_incident": "C-201 high vibration trip (Aug 2025)",
                "key_finding": "Loose foundation bolts were the root cause of C-201 trip at 12.5 mm/s, resulting in 18 hours production loss. Foundation checks were not in the PM checklist.",
                "lesson": "Reciprocating compressor PM procedures must include foundation bolt torque verification. OEM manual revisions should trigger PM procedure reviews via MOC.",
                "actions_taken": "PM procedure updated. MOC process enhanced to include PM procedure change management.",
                "applicability": "All reciprocating compressors and large rotating machinery",
                "date": "2025-08-16"
            },
            {
                "id": "LL-003",
                "title": "Crude Blend Changes Must Trigger Downstream Equipment Review",
                "source_incident": "HE-301 accelerated fouling (2025-2026)",
                "key_finding": "A crude blend change with higher asphaltene content was not communicated to operations via MOC. Heat exchanger fouling rate increased 60%, and cleaning schedule was not adjusted.",
                "lesson": "Any crude blend or feed quality change must be treated as a Management of Change with mandatory review of downstream equipment impact — especially heat exchangers and catalyst life.",
                "actions_taken": "MOC procedure updated. Fouling monitoring frequency increased.",
                "applicability": "All process units receiving variable quality feeds",
                "date": "2026-01-10"
            },
            {
                "id": "LL-004",
                "title": "Flange Management Program Essential for H₂ Service",
                "source_incident": "C-201 suction flange H₂ leak near-miss (Jun 2026)",
                "key_finding": "Gasket deterioration in H₂ service went undetected until leak occurred during operator rounds. Standard gasket material had shorter life than expected in H₂ environment.",
                "lesson": "Implement systematic flange management program per ASME PCC-1. H₂ service flanges require spiral wound gaskets with specific filler material and controlled bolt torquing.",
                "actions_taken": "Flange management procedure under development. H₂ service gasket specification being revised.",
                "applicability": "All flanged connections in hydrogen, H₂S, and high-pressure hydrocarbon service",
                "date": "2026-06-05"
            },
            {
                "id": "LL-005",
                "title": "Safety-Critical Instrument Testing Frequency Must Match Service Severity",
                "source_incident": "XV-501 ESD valve stroke time degradation (Dec 2025)",
                "key_finding": "Annual partial stroke testing was insufficient to detect gradual actuator degradation. Stroke time had degraded from 1.8s to 3.2s between annual tests.",
                "lesson": "Safety-critical instrumentation in severe service (high temperature, corrosive) should have quarterly PST minimum. Consider continuous online monitoring for SIL-rated loops.",
                "actions_taken": "PST frequency increased to quarterly for all ESD valves. Online valve monitoring being evaluated.",
                "applicability": "All SIF/SIL-rated instruments and ESD valves",
                "date": "2025-12-10"
            },
        ]

    def get_risk_alerts(self) -> List[Dict[str, Any]]:
        """Get active risk alerts based on pattern analysis."""
        return [
            {
                "id": "ALERT-001",
                "title": "HE-301 Tube Failure Risk — Imminent",
                "severity": "Critical",
                "equipment": "HE-301",
                "description": "Tube side ΔP at 2.8 bar (design limit: 3.5 bar). If fouling continues at current rate, design limit will be exceeded within 15 days, risking tube rupture or forced shutdown.",
                "recommended_action": "Execute chemical cleaning per MOC-2026-003 within 7 days",
                "probability": "85%",
                "consequence": "Unplanned CDU shutdown (estimated ₹45 lakhs/day production loss)"
            },
            {
                "id": "ALERT-002",
                "title": "XV-501 ESD Valve May Not Perform Safety Function",
                "severity": "Critical",
                "equipment": "XV-501",
                "description": "Stroke time degraded to 3.2s (target: 2.0s, SIL requirement: <2.5s). Valve may not close fast enough during emergency to provide required safety function.",
                "recommended_action": "Schedule actuator overhaul. Consider interim risk mitigation (additional manual isolation capability)",
                "probability": "40% (probability of demand) × 60% (probability of failure on demand)",
                "consequence": "Inadequate emergency isolation — potential flare system overload"
            },
            {
                "id": "ALERT-003",
                "title": "C-201 Vibration Trending Upward",
                "severity": "High",
                "equipment": "C-201",
                "description": "Current vibration 8.2 mm/s and trending upward over last 30 days (was 6.5 mm/s). Alert threshold: 7.1 mm/s, Alarm threshold: 11.2 mm/s.",
                "recommended_action": "Increase monitoring frequency to daily. Plan inspection during next opportunity shutdown.",
                "probability": "35%",
                "consequence": "Compressor trip — 18-24 hours production loss (based on Aug 2025 precedent)"
            },
            {
                "id": "ALERT-004",
                "title": "Monsoon Season CUI Risk Elevated",
                "severity": "Medium",
                "equipment": "CDU Piping, V-401 Nozzles",
                "description": "Monsoon season (Jul-Sep) historically accounts for 70% of CUI findings. Several insulation jackets in CDU area have visible damage from last inspection.",
                "recommended_action": "Conduct CUI-focused walkdown of insulated piping in 60-120°C service range",
                "probability": "50%",
                "consequence": "Pipe wall thinning — potential leak if undetected over 2+ monsoon seasons"
            },
        ]


# Global singleton
failure_analyzer = FailurePatternAnalyzer()

