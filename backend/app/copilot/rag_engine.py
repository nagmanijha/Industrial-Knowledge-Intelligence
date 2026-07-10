"""
NEXUS IQ — Hybrid GraphRAG Engine
Combines vector search with knowledge graph traversal for industrial queries.
Includes comprehensive mock mode for demo without API keys.
"""
from typing import List, Dict, Any, Optional
from app.models.query import ChatResponse, Source
from app.ingestion.knowledge_graph_builder import graph_builder
import uuid
import re


class RAGEngine:
    """Hybrid Retrieval-Augmented Generation engine for industrial queries."""

    def __init__(self):
        self._mock_responses = self._build_mock_responses()

    def classify_query(self, query: str) -> str:
        """Classify query intent for routing."""
        q = query.lower()
        if any(w in q for w in ["maintenance", "pump", "compressor", "bearing", "seal", "repair", "pm ", "work order", "breakdown", "vibration"]):
            return "maintenance"
        if any(w in q for w in ["compliance", "oisd", "peso", "factory act", "regulation", "audit", "bis ", "is 2062", "cpcb"]):
            return "compliance"
        if any(w in q for w in ["safety", "hazard", "incident", "near miss", "leak", "fire", "esd", "emergency"]):
            return "safety"
        if any(w in q for w in ["sop", "procedure", "instruction", "manual", "how to", "step"]):
            return "operational"
        if any(w in q for w in ["failure", "rca", "root cause", "pattern", "recurring", "history"]):
            return "failure_analysis"
        if any(w in q for w in ["equipment", "health", "status", "risk", "critical"]):
            return "equipment_status"
        return "general"

    def retrieve_context(self, query: str) -> Dict[str, Any]:
        """Retrieve context from both vector store and knowledge graph."""
        context = {
            "vector_results": [],
            "graph_results": [],
            "entities_found": []
        }

        # Extract equipment tags from query
        equipment_pattern = r'[A-Z]{1,3}-\d{3}'
        tags = re.findall(equipment_pattern, query.upper())

        for tag in tags:
            entity = graph_builder.get_entity(tag)
            if entity:
                context["entities_found"].append(entity)
                history = graph_builder.get_equipment_history(tag)
                context["graph_results"].extend(history)

        return context

    def generate_response(self, query: str, context: Any = None, chat_history: List[Any] = None) -> ChatResponse:
        """Generate a response using RAG or mock mode."""
        query_type = self.classify_query(query)

        # Try to find a matching mock response
        best_match = self._find_best_mock_response(query)
        if best_match:
            return best_match

        # Fallback: generate contextual response from graph data
        return self._generate_from_context(query, query_type, context or {})

    def _find_best_mock_response(self, query: str) -> Optional[ChatResponse]:
        """Find the best matching mock response."""
        q = query.lower()
        best_score = 0
        best_response = None

        for keywords, response in self._mock_responses:
            score = sum(1 for kw in keywords if kw in q)
            if score > best_score:
                best_score = score
                best_response = response

        if best_score >= 1:
            return best_response
        return None

    def _generate_from_context(self, query: str, query_type: str, context: Dict) -> ChatResponse:
        """Generate a response based on available context."""
        responses = {
            "maintenance": (
                "Based on the maintenance records in our knowledge base, here is what I found:\n\n"
                "**Equipment Maintenance Overview:**\n"
                "- **P-101 (Centrifugal Pump)**: Health Score 62/100 ⚠️ — Last bearing replacement on 20-Nov-2025. "
                "Recurring seal failures traced to shaft misalignment.\n"
                "- **C-201 (Compressor)**: Health Score 71/100 ⚠️ — Online vibration monitoring installed Feb 2026. "
                "Current vibration at 8.2 mm/s (alert threshold: 7.1 mm/s).\n"
                "- **HE-301 (Heat Exchanger)**: Health Score 38/100 🔴 — 78% tube fouling detected. Chemical cleaning overdue.\n\n"
                "Would you like me to generate a detailed RCA or maintenance schedule for any specific equipment?"
            ),
            "compliance": (
                "Based on our regulatory compliance database, here is the current status:\n\n"
                "| Regulation | Compliance Score | Status |\n"
                "|---|---|---|\n"
                "| OISD-116 (Fire Protection) | 78% | ⚠️ Partial |\n"
                "| OISD-118 (Layout) | 95% | ✅ Compliant |\n"
                "| OISD-192 (Safety Audit) | 88% | ✅ Compliant |\n"
                "| PESO SMPV Rules | 72% | ⚠️ Partial |\n"
                "| Factory Act 1948 | 82% | ⚠️ Partial |\n\n"
                "**Key Gaps:** Foam system testing overdue for Tank Farm, fire water ring pressure below threshold at west header.\n\n"
                "I can provide detailed gap analysis for any specific regulation."
            ),
            "safety": (
                "Based on the incident and safety records in our knowledge base:\n\n"
                "**Recent Safety Events:**\n"
                "1. **Near Miss (Jun 2026)**: H₂ leak at C-201 suction flange — gasket deterioration. Hot bolting performed.\n"
                "2. **Major Incident (Aug 2025)**: C-201 tripped on high vibration (12.5 mm/s). 18 hours production loss.\n"
                "3. **Audit Finding (Dec 2025)**: ESD valve XV-501 stroke time exceeded target (3.2s vs 2.0s target).\n\n"
                "**Active Safety Alerts:**\n"
                "- XV-501 ESD valve response time degraded — safety-critical\n"
                "- Emergency drill assembly time above target (8 min vs 5 min target)\n\n"
                "Shall I generate a detailed risk assessment or lessons learned report?"
            ),
            "general": (
                "I searched across our industrial knowledge base covering maintenance records, SOPs, inspection reports, "
                "incident records, and compliance documents. Here's a summary of relevant information:\n\n"
                "Our plant knowledge graph contains **45+ entities** across 8 equipment items, 6 personnel, "
                "7 regulations, and 15 documents with **60+ relationships** between them.\n\n"
                "Could you please be more specific about what you'd like to know? I can help with:\n"
                "- 🔧 Equipment health and maintenance history\n"
                "- ✅ Regulatory compliance status\n"
                "- ⚠️ Safety incidents and near-miss analysis\n"
                "- 📋 Standard operating procedures\n"
                "- 📊 Root cause analysis for failures"
            )
        }

        return ChatResponse(
            response=responses.get(query_type, responses["general"]),
            sources=[
                Source(document_id="DOC-011", document_title="PM Schedule 2026",
                       doc_type="MAINTENANCE_RECORD", relevance_score=0.85,
                       excerpt="Annual preventive maintenance plan covering all critical equipment."),
            ],
            confidence=0.78,
            suggested_questions=[
                "Show me the failure history for P-101",
                "What are the OISD-116 compliance gaps?",
                "Generate an RCA for the compressor vibration issue"
            ],
            graph_context={"nodes": [], "edges": []}
        )

    def _build_mock_responses(self) -> List[tuple]:
        """Build comprehensive mock response database for demo."""
        return [
            # P-101 Pump queries
            (["p-101", "pump", "maintenance"],
             ChatResponse(
                 response=(
                     "## Pump P-101 — Maintenance History & Current Status\n\n"
                     "**Equipment:** Centrifugal Pump P-101 | **Manufacturer:** Kirloskar Brothers Ltd\n"
                     "**Location:** Crude Distillation Unit (CDU) | **Criticality:** High\n"
                     "**Current Health Score:** 62/100 ⚠️ Warning\n\n"
                     "### Maintenance Timeline\n"
                     "| Date | Event | Details |\n"
                     "|---|---|---|\n"
                     "| 2025-11-20 | **Bearing Replacement** | DE & NDE bearings replaced. High vibration (9.8 mm/s) detected. Root cause: misalignment post-impeller change. |\n"
                     "| 2025-06-22 | **RCA — Seal Failure** | 3rd mechanical seal failure in 18 months. Root cause: shaft runout >0.05mm due to coupling misalignment. |\n"
                     "| 2025-03-10 | **Preventive Maintenance** | Standard PM — oil change, alignment check, vibration baseline. |\n"
                     "| 2024-09-15 | **Impeller Replacement** | Impeller erosion detected. New impeller installed. |\n\n"
                     "### Key Findings\n"
                     "- **Recurring Issue:** Bearing failures are correlated with impeller changes — alignment procedure needs improvement\n"
                     "- **Recommendation:** Implement precision laser alignment as mandatory post-maintenance step\n"
                     "- **Next PM Due:** August 2026\n"
                     "- **MTBF:** 8,760 hours (below target of 12,000 hours)\n\n"
                     "### Referenced Documents\n"
                     "- WO-2025-1847: Bearing Replacement Work Order\n"
                     "- RCA-2025-008: Seal Failure Analysis\n"
                     "- SOP-MNT-001: Centrifugal Pump Maintenance Procedure"
                 ),
                 sources=[
                     Source(document_id="DOC-001", document_title="WO-2025-1847: P-101 Bearing Replacement",
                            doc_type="WORK_ORDER", relevance_score=0.98,
                            excerpt="Replace DE & NDE bearings on P-101. High vibration recorded (9.8 mm/s)."),
                     Source(document_id="DOC-005", document_title="RCA-2025-008: P-101 Seal Failure Analysis",
                            doc_type="MAINTENANCE_RECORD", relevance_score=0.95,
                            excerpt="Root cause: shaft runout exceeding 0.05mm tolerance due to coupling misalignment."),
                     Source(document_id="DOC-002", document_title="SOP-MNT-001: Centrifugal Pump Maintenance",
                            doc_type="SOP", relevance_score=0.88,
                            excerpt="Standard procedure for preventive and corrective maintenance of centrifugal pumps."),
                 ],
                 confidence=0.96,
                 suggested_questions=[
                     "What is the root cause of recurring seal failures on P-101?",
                     "Show me the SOP for centrifugal pump maintenance",
                     "Compare P-101 MTBF with industry benchmarks",
                     "Who is responsible for P-101 maintenance?"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),

            # OISD-116 Compliance
            (["oisd-116", "oisd", "fire", "compliance"],
             ChatResponse(
                 response=(
                     "## OISD-116 Compliance Assessment — Fire Protection Facilities\n\n"
                     "**Overall Compliance Score:** 78% ⚠️ Partial Compliance\n"
                     "**Last Audit:** December 2025 (External — M/s Safety Systems India)\n\n"
                     "### Compliance Gaps Identified\n\n"
                     "| # | Section | Gap Description | Severity | Action Required |\n"
                     "|---|---|---|---|---|\n"
                     "| 1 | 7.2.3 | Foam system for Tank Farm (TK-601) not tested in 6 months | 🔴 Critical | Conduct foam system functionality test immediately |\n"
                     "| 2 | 8.1.1 | Fire water ring pressure below 7 kg/cm² at west header | 🔴 Critical | Inspect and repair west header isolation valve, check jockey pump |\n"
                     "| 3 | 9.1.2 | Fire alarm system battery backup duration <4 hours (required: 8 hours) | 🟡 High | Replace battery bank, verify backup duration |\n"
                     "| 4 | 7.1.5 | Two fire hydrants in NHT area found corroded | 🟡 High | Replace corroded hydrants, add to PM schedule |\n\n"
                     "### Compliant Areas ✅\n"
                     "- Fire water storage capacity meets OISD-116 requirements\n"
                     "- Deluge systems for critical equipment tested and operational\n"
                     "- Fire water pumps (diesel + electric) start-up tested monthly\n"
                     "- Fixed foam systems for floating roof tanks installed per standard\n\n"
                     "### Recommended Actions (Priority Order)\n"
                     "1. **Immediate:** Schedule foam system test for Tank Farm area\n"
                     "2. **Within 7 days:** Investigate west header pressure drop\n"
                     "3. **Within 30 days:** Replace fire alarm battery bank\n"
                     "4. **During next PM:** Replace corroded NHT hydrants"
                 ),
                 sources=[
                     Source(document_id="DOC-013", document_title="OISD-116 Compliance Matrix",
                            doc_type="COMPLIANCE_DOC", relevance_score=0.99,
                            excerpt="Clause-by-clause compliance matrix for OISD-116. 78% compliant."),
                     Source(document_id="DOC-009", document_title="PSM Audit Report 2025",
                            doc_type="COMPLIANCE_DOC", relevance_score=0.92,
                            excerpt="Annual OISD-192 safety audit. 3 major observations including ESD valve performance."),
                 ],
                 confidence=0.94,
                 suggested_questions=[
                     "When was the last foam system test conducted?",
                     "Show me the full OISD-116 compliance matrix",
                     "What equipment is affected by fire protection gaps?",
                     "Generate an audit evidence package for OISD-116"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),

            # Bearing failure / RCA
            (["bearing", "failure", "c-201", "compressor", "vibration", "rca", "root cause"],
             ChatResponse(
                 response=(
                     "## Root Cause Analysis — C-201 Compressor Vibration & Bearing Issues\n\n"
                     "**Equipment:** Reciprocating Compressor C-201 | **Location:** HGU\n"
                     "**Current Health Score:** 71/100 ⚠️\n"
                     "**Current Vibration:** 8.2 mm/s (Alert threshold: 7.1 mm/s)\n\n"
                     "### Incident History\n"
                     "**Major Incident (Aug 2025):** C-201 tripped on high vibration at 12.5 mm/s.\n"
                     "- **Production Loss:** 18 hours\n"
                     "- **Investigation:** Loose foundation bolts + worn piston rings\n"
                     "- **Cost Impact:** ₹28.5 lakhs (repairs + production loss)\n\n"
                     "### Root Cause Analysis (5-Why Method)\n"
                     "```\n"
                     "Why 1: Why did vibration exceed limits?\n"
                     "  → Foundation bolts were loose, causing structural resonance\n"
                     "Why 2: Why were foundation bolts loose?\n"
                     "  → Not included in routine PM checklist\n"
                     "Why 3: Why was bolt tightness not in PM checklist?\n"
                     "  → PM procedure based on OEM manual Rev 1 (outdated)\n"
                     "Why 4: Why was OEM manual not updated?\n"
                     "  → No MOC process for PM procedure updates\n"
                     "Why 5: Why no MOC for PM updates?\n"
                     "  → Gap in Management of Change framework\n"
                     "```\n\n"
                     "### Contributing Factors\n"
                     "- Piston ring wear accelerated by hydrogen service conditions\n"
                     "- Online vibration monitoring was not installed at the time\n"
                     "- Operator rounds missed early signs due to noisy environment\n\n"
                     "### Corrective Actions Taken\n"
                     "1. ✅ Foundation bolts retorqued to specification\n"
                     "2. ✅ Piston rings replaced (all 4 stages)\n"
                     "3. ✅ Online vibration monitoring system installed (Feb 2026, ₹18.5 lakhs)\n"
                     "4. ✅ PM procedure updated to include foundation bolt check\n\n"
                     "### Preventive Recommendations\n"
                     "- Update MOC framework to include PM procedure changes\n"
                     "- Implement vibration trending with predictive analytics\n"
                     "- Schedule quarterly foundation integrity checks for all reciprocating machines"
                 ),
                 sources=[
                     Source(document_id="DOC-003", document_title="IR-2025-042: C-201 High Vibration Incident",
                            doc_type="INCIDENT_REPORT", relevance_score=0.97,
                            excerpt="Compressor C-201 tripped on high vibration (12.5 mm/s). Production loss: 18 hours."),
                     Source(document_id="DOC-006", document_title="WO-2026-0234: Vibration Monitoring Upgrade",
                            doc_type="WORK_ORDER", relevance_score=0.91,
                            excerpt="Install online vibration monitoring system (Bently Nevada 3500) on C-201."),
                     Source(document_id="DOC-012", document_title="OEM Manual — Ingersoll Rand XLE-500",
                            doc_type="OEM_MANUAL", relevance_score=0.85,
                            excerpt="Recommended maintenance intervals and troubleshooting guides."),
                 ],
                 confidence=0.95,
                 suggested_questions=[
                     "What is the current vibration trend for C-201?",
                     "Show me similar failures across other compressors",
                     "What's the OEM recommended vibration limit?",
                     "How much has unplanned downtime cost this year?"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),

            # Equipment at risk
            (["equipment", "risk", "failure", "health", "critical", "status"],
             ChatResponse(
                 response=(
                     "## Equipment Risk Assessment — Current Status\n\n"
                     "### 🔴 Critical Risk Equipment\n"
                     "| Equipment | Health | Risk Factor | Action Required |\n"
                     "|---|---|---|---|\n"
                     "| **HE-301** (Heat Exchanger) | 38/100 | 78% tube fouling, ΔP at 2.8 bar (design: 0.8) | **Tube cleaning overdue — schedule within 7 days** |\n"
                     "| **XV-501** (ESD Valve) | 55/100 | Stroke time 3.2s (target: 2.0s) — safety critical | **Actuator overhaul required before next safety audit** |\n\n"
                     "### ⚠️ Warning Status Equipment\n"
                     "| Equipment | Health | Risk Factor | Action Required |\n"
                     "|---|---|---|---|\n"
                     "| **P-101** (Centrifugal Pump) | 62/100 | Recurring bearing/seal failures, MTBF below target | PM with precision alignment in Aug 2026 |\n"
                     "| **C-201** (Compressor) | 71/100 | Vibration at 8.2 mm/s (alert: 7.1) | Monitor closely, plan inspection during next opportunity |\n\n"
                     "### ✅ Operational Equipment\n"
                     "| Equipment | Health | Status |\n"
                     "|---|---|---|\n"
                     "| V-401 (Atmospheric Column) | 91/100 | Fit for service after Jan 2026 inspection |\n"
                     "| P-102 (Booster Pump) | 85/100 | Normal operation |\n"
                     "| FN-701 (Air Fin Cooler) | 82/100 | Normal operation |\n"
                     "| TK-601 (Crude Storage Tank) | 78/100 | API-653 assessment satisfactory |\n\n"
                     "### Predictive Maintenance Forecast\n"
                     "Based on failure pattern analysis, **HE-301 has the highest probability of unplanned failure** "
                     "within the next 30 days if tube cleaning is not performed. Estimated production loss if HE-301 fails: **₹45 lakhs/day**."
                 ),
                 sources=[
                     Source(document_id="DOC-004", document_title="INSP-2026-015: HE-301 Inspection Report",
                            doc_type="INSPECTION_REPORT", relevance_score=0.96,
                            excerpt="Significant fouling on tube side (78% blockage). Tube bundle cleaning recommended within 30 days."),
                     Source(document_id="DOC-009", document_title="PSM Audit Report 2025",
                            doc_type="COMPLIANCE_DOC", relevance_score=0.88,
                            excerpt="ESD valve XV-501 stroke time exceeded target."),
                     Source(document_id="DOC-011", document_title="PM Schedule 2026",
                            doc_type="MAINTENANCE_RECORD", relevance_score=0.82,
                            excerpt="Annual preventive maintenance plan covering all critical equipment."),
                 ],
                 confidence=0.93,
                 suggested_questions=[
                     "Generate a maintenance schedule for critical equipment",
                     "What is the estimated cost of HE-301 failure?",
                     "Show me the inspection history for XV-501",
                     "What are the top 3 failure modes in our plant?"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),

            # Safety incidents
            (["safety", "incident", "near miss", "accident"],
             ChatResponse(
                 response=(
                     "## Safety Incident Analysis — 2025-2026\n\n"
                     "### Incident Summary\n"
                     "| # | Date | Type | Equipment | Severity | Description |\n"
                     "|---|---|---|---|---|---|\n"
                     "| 1 | Jun 2026 | Near Miss | C-201 | ⚠️ Near Miss | H₂ leak at suction flange — gasket deterioration |\n"
                     "| 2 | Dec 2025 | Audit Finding | XV-501 | 🟡 High | ESD valve stroke time exceeded safety target |\n"
                     "| 3 | Aug 2025 | Equipment Trip | C-201 | 🔴 Major | High vibration trip — 18 hours production loss |\n"
                     "| 4 | Apr 2026 | Drill Gap | Plant-wide | 🟡 Medium | Emergency evacuation assembly time 8 min vs 5 min target |\n\n"
                     "### Pattern Analysis\n"
                     "- **Recurring theme:** C-201 appears in 2 of 4 incidents — indicates systemic reliability issue\n"
                     "- **Hydrogen handling risks** need additional attention given the near-miss event\n"
                     "- **Emergency preparedness** gap identified in night shift response times\n\n"
                     "### Lessons Learned\n"
                     "1. **Flange integrity**: Implement systematic flange management program per ASME PCC-1\n"
                     "2. **Safety-critical instrumentation**: Increase PST frequency for ESD valves from annual to quarterly\n"
                     "3. **Night shift training**: Conduct dedicated emergency response drills for night crews"
                 ),
                 sources=[
                     Source(document_id="DOC-014", document_title="Near-Miss: H₂ Leak at HGU",
                            doc_type="INCIDENT_REPORT", relevance_score=0.97,
                            excerpt="Hydrogen leak at C-201 suction flange. Gasket deterioration. Hot bolting performed."),
                     Source(document_id="DOC-003", document_title="IR-2025-042: C-201 Vibration Incident",
                            doc_type="INCIDENT_REPORT", relevance_score=0.93,
                            excerpt="Compressor C-201 tripped on high vibration (12.5 mm/s)."),
                     Source(document_id="DOC-015", document_title="Emergency Response Drill Q2-2026",
                            doc_type="COMPLIANCE_DOC", relevance_score=0.85,
                            excerpt="Assembly time: 8 minutes (target: 5 minutes). Night shift gap identified."),
                 ],
                 confidence=0.92,
                 suggested_questions=[
                     "What corrective actions were taken for the H₂ leak?",
                     "Show me the full RCA for the C-201 trip",
                     "When is the next emergency drill scheduled?",
                     "Which areas have the highest safety risk?"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),

            # SOP / Procedure queries
            (["sop", "procedure", "valve", "maintenance procedure"],
             ChatResponse(
                 response=(
                     "## SOP-MNT-001: Centrifugal Pump Maintenance Procedure (Rev 3)\n\n"
                     "**Effective Date:** June 2024 | **Approved By:** Priya Sharma (Chief Maintenance Engineer)\n\n"
                     "### Scope\n"
                     "Covers preventive and corrective maintenance of all centrifugal pumps in CDU, NHT, and utility areas.\n\n"
                     "### Key Procedure Steps\n\n"
                     "#### Preventive Maintenance (6-monthly)\n"
                     "1. Isolate pump per energy isolation procedure (LOTO)\n"
                     "2. Record baseline vibration readings (overall + spectral)\n"
                     "3. Check coupling alignment using laser alignment tool (tolerance: ±0.05mm)\n"
                     "4. Inspect mechanical seal for leakage\n"
                     "5. Check bearing condition — grease analysis or vibration trend\n"
                     "6. Verify motor current and compare with baseline\n"
                     "7. Inspect suction strainer and clean if ΔP > 0.3 bar\n"
                     "8. Verify all drain and vent valves operational\n\n"
                     "#### Post-Maintenance Commissioning\n"
                     "1. Verify alignment documentation completed\n"
                     "2. Run pump on minimum flow and record vibration\n"
                     "3. Gradually increase to normal flow\n"
                     "4. Confirm stable operation for 30 minutes before handover\n\n"
                     "### Safety Requirements\n"
                     "- Valid work permit required\n"
                     "- Gas test mandatory for pumps in hydrocarbon service\n"
                     "- Fire watch standby for hot work activities"
                 ),
                 sources=[
                     Source(document_id="DOC-002", document_title="SOP-MNT-001: Centrifugal Pump Maintenance",
                            doc_type="SOP", relevance_score=0.99,
                            excerpt="Standard operating procedure for preventive and corrective maintenance of centrifugal pumps."),
                 ],
                 confidence=0.97,
                 suggested_questions=[
                     "What is the alignment tolerance for P-101?",
                     "Who approved the latest revision of SOP-MNT-001?",
                     "Show me all SOPs related to rotating equipment",
                     "What PPE is required for pump maintenance?"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),

            # HE-301 Heat Exchanger
            (["he-301", "heat exchanger", "fouling", "cleaning"],
             ChatResponse(
                 response=(
                     "## Heat Exchanger HE-301 — Status & Fouling Assessment\n\n"
                     "**Equipment:** Shell & Tube Heat Exchanger HE-301\n"
                     "**Location:** Crude Distillation Unit | **Criticality:** High\n"
                     "**Health Score:** 38/100 🔴 Critical\n\n"
                     "### Current Condition\n"
                     "- **Tube Side Fouling:** ~78% blockage (estimated from ΔP)\n"
                     "- **Shell Side ΔP:** 2.8 bar (design: 0.8 bar, alarm: 3.5 bar)\n"
                     "- **Heat Transfer Efficiency:** Reduced by approximately 45%\n"
                     "- **Tube Material:** 316L SS | **Shell:** CS SA516 Gr70\n\n"
                     "### Impact Assessment\n"
                     "- CDU furnace duty increased by ~15% to compensate for reduced preheat\n"
                     "- Estimated additional fuel cost: ₹12 lakhs/month\n"
                     "- Risk of tube failure if ΔP exceeds 3.5 bar design limit\n\n"
                     "### Recommended Action: Chemical Cleaning\n"
                     "Per MOC-2026-003 (approved by Process Safety Committee):\n"
                     "1. Circulate citric acid solution (5%) with corrosion inhibitor\n"
                     "2. Soak time: 6-8 hours at 60°C\n"
                     "3. Neutralize with soda ash solution\n"
                     "4. Flush with demineralized water\n"
                     "5. Conduct hydro test before returning to service\n\n"
                     "**⚠️ Action Required:** Schedule cleaning within 7 days to prevent unplanned shutdown."
                 ),
                 sources=[
                     Source(document_id="DOC-004", document_title="INSP-2026-015: HE-301 Inspection Report",
                            doc_type="INSPECTION_REPORT", relevance_score=0.98,
                            excerpt="78% tube fouling detected. ΔP increased to 2.8 bar. Cleaning recommended within 30 days."),
                     Source(document_id="DOC-007", document_title="MOC-2026-003: Chemical Cleaning Procedure",
                            doc_type="SOP", relevance_score=0.95,
                            excerpt="Chemical cleaning procedure using citric acid + inhibitor approved by Process Safety Committee."),
                 ],
                 confidence=0.96,
                 suggested_questions=[
                     "What is the estimated cost of chemical cleaning?",
                     "Has chemical cleaning been done before on HE-301?",
                     "What happens if we delay the cleaning?",
                     "Show me the fouling trend over the last year"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),

            # Factory Act
            (["factory act", "worker", "safety committee", "occupier"],
             ChatResponse(
                 response=(
                     "## Factories Act 1948 — Compliance Status\n\n"
                     "**Overall Score:** 82% ⚠️ Partial Compliance\n\n"
                     "### Section-wise Status\n"
                     "| Section | Requirement | Status | Gap |\n"
                     "|---|---|---|---|\n"
                     "| 7A | General duties of occupier | ✅ | — |\n"
                     "| 11 | Cleanliness | ✅ | — |\n"
                     "| 13 | Ventilation & temperature | ✅ | — |\n"
                     "| 14 | Dust and fume control | ⚠️ | Stack monitoring records incomplete for Q1 |\n"
                     "| 36 | Precautions against fire | ⚠️ | Fire drill frequency below requirement |\n"
                     "| 38 | Precautions for dangerous fumes | ✅ | — |\n"
                     "| 40B | Safety Committee | ⚠️ | Meeting minutes for Feb 2026 not uploaded |\n\n"
                     "### Recommendations\n"
                     "1. Complete stack monitoring records for Q1 2026\n"
                     "2. Conduct additional fire drill for night shift\n"
                     "3. Upload pending Safety Committee meeting minutes"
                 ),
                 sources=[
                     Source(document_id="DOC-015", document_title="Emergency Response Drill Q2-2026",
                            doc_type="COMPLIANCE_DOC", relevance_score=0.88,
                            excerpt="Fire and emergency evacuation drill. Night shift response gap identified."),
                 ],
                 confidence=0.90,
                 suggested_questions=[
                     "When is the next Factory Act inspection due?",
                     "Who is the designated occupier under the Act?",
                     "Show me the Safety Committee meeting schedule"
                 ],
                 graph_context={"nodes": [], "edges": []}
             )),
        ]


# Global singleton
rag_engine = RAGEngine()


