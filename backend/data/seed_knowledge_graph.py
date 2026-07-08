"""
NEXUS IQ — Seed Knowledge Graph with Realistic Industrial Data
Pre-populates the system with comprehensive sample data for an Indian petrochemical refinery.
"""
import uuid
from datetime import datetime, timedelta
from app.models.entity import Entity, EntityType, Relationship
from app.models.document import Document, DocType
from app.ingestion.knowledge_graph_builder import graph_builder


def seed_data():
    """Seed the knowledge graph with comprehensive industrial data."""

    # =========================================================================
    # EQUIPMENT ENTITIES
    # =========================================================================
    equipment = [
        Entity(id="P-101", name="Centrifugal Pump P-101", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Centrifugal Pump", "manufacturer": "Kirloskar Brothers Ltd",
                            "location": "Crude Distillation Unit (CDU)", "criticality": "High",
                            "commissioned": "2018-03-15", "capacity": "450 m³/hr",
                            "operating_temp": "65°C", "operating_pressure": "12 bar",
                            "health_score": 62, "status": "Warning",
                            "last_maintenance": "2025-11-20", "next_maintenance": "2026-08-01",
                            "mtbf_hours": 8760, "failure_count": 4}, document_ids=["DOC-001", "DOC-005", "DOC-011"]),

        Entity(id="P-102", name="Booster Pump P-102", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Reciprocating Pump", "manufacturer": "WPIL Ltd",
                            "location": "Naphtha Hydrotreater (NHT)", "criticality": "Medium",
                            "commissioned": "2019-06-10", "capacity": "120 m³/hr",
                            "health_score": 85, "status": "Operational",
                            "last_maintenance": "2026-05-10", "next_maintenance": "2026-11-10"}, document_ids=["DOC-002"]),

        Entity(id="C-201", name="Reciprocating Compressor C-201", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Reciprocating Compressor", "manufacturer": "Ingersoll Rand India",
                            "location": "Hydrogen Generation Unit (HGU)", "criticality": "Critical",
                            "commissioned": "2017-01-20", "capacity": "5000 Nm³/hr",
                            "operating_temp": "180°C", "operating_pressure": "45 bar",
                            "health_score": 71, "status": "Warning",
                            "last_maintenance": "2026-02-15", "next_maintenance": "2026-08-15",
                            "mtbf_hours": 6500, "failure_count": 6}, document_ids=["DOC-003", "DOC-006", "DOC-012"]),

        Entity(id="HE-301", name="Shell & Tube Heat Exchanger HE-301", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Shell & Tube Heat Exchanger", "manufacturer": "Godrej Process Equipment",
                            "location": "Crude Distillation Unit (CDU)", "criticality": "High",
                            "commissioned": "2018-03-15", "tubes": "316L SS", "shell": "CS SA516 Gr70",
                            "design_pressure": "25 bar", "design_temp": "400°C",
                            "health_score": 38, "status": "Critical",
                            "last_maintenance": "2025-09-10", "next_maintenance": "2026-07-25",
                            "fouling_factor": 0.78, "failure_count": 3}, document_ids=["DOC-004", "DOC-007"]),

        Entity(id="V-401", name="Atmospheric Column V-401", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Distillation Column", "manufacturer": "L&T Heavy Engineering",
                            "location": "Crude Distillation Unit (CDU)", "criticality": "Critical",
                            "commissioned": "2017-06-01", "height": "48m", "diameter": "6.2m",
                            "trays": 42, "design_pressure": "3.5 bar",
                            "health_score": 91, "status": "Operational",
                            "last_maintenance": "2026-01-15", "next_maintenance": "2027-01-15"}, document_ids=["DOC-008"]),

        Entity(id="XV-501", name="Emergency Shutdown Valve XV-501", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Control Valve (ESD)", "manufacturer": "Emerson (Fisher)",
                            "location": "Flare Header System", "criticality": "Critical",
                            "commissioned": "2019-02-01", "size": "12 inch", "class": "300#",
                            "actuator": "Pneumatic Spring-Return",
                            "health_score": 55, "status": "Warning",
                            "last_maintenance": "2026-03-01", "next_maintenance": "2026-09-01",
                            "stroke_time": "3.2s", "target_stroke_time": "2.0s"}, document_ids=["DOC-009", "DOC-013"]),

        Entity(id="TK-601", name="Crude Oil Storage Tank TK-601", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Floating Roof Storage Tank", "manufacturer": "BHEL",
                            "location": "Tank Farm Area", "criticality": "High",
                            "commissioned": "2016-12-01", "capacity": "65000 KL",
                            "health_score": 78, "status": "Operational",
                            "last_maintenance": "2026-04-20", "next_maintenance": "2027-04-20"}, document_ids=["DOC-010"]),

        Entity(id="FN-701", name="Air Fin Cooler FN-701", entity_type=EntityType.EQUIPMENT,
               attributes={"type": "Air Fin Cooler", "manufacturer": "GEI Industrial Systems",
                            "location": "Naphtha Hydrotreater (NHT)", "criticality": "Medium",
                            "commissioned": "2018-06-01", "fans": 4,
                            "health_score": 82, "status": "Operational"}, document_ids=[]),
    ]

    # =========================================================================
    # PERSONNEL ENTITIES
    # =========================================================================
    personnel = [
        Entity(id="EMP-001", name="Rajesh Kumar", entity_type=EntityType.PERSONNEL,
               attributes={"role": "Plant Manager", "department": "Operations",
                            "experience_years": 28, "certification": "Chartered Engineer (IEI)",
                            "phone": "+91-9876XXXXXX"}, document_ids=[]),

        Entity(id="EMP-002", name="Priya Sharma", entity_type=EntityType.PERSONNEL,
               attributes={"role": "Chief Maintenance Engineer", "department": "Maintenance",
                            "experience_years": 18, "certification": "CMRP",
                            "specialization": "Rotating Equipment"}, document_ids=["DOC-001", "DOC-005"]),

        Entity(id="EMP-003", name="Amit Patel", entity_type=EntityType.PERSONNEL,
               attributes={"role": "Safety Officer", "department": "HSE",
                            "experience_years": 15, "certification": "NEBOSH IGC",
                            "responsibility": "OISD Compliance"}, document_ids=["DOC-009", "DOC-013"]),

        Entity(id="EMP-004", name="Deepak Verma", entity_type=EntityType.PERSONNEL,
               attributes={"role": "Instrument Engineer", "department": "Instrumentation",
                            "experience_years": 12}, document_ids=["DOC-006"]),

        Entity(id="EMP-005", name="Sunita Reddy", entity_type=EntityType.PERSONNEL,
               attributes={"role": "Process Engineer", "department": "Process Engineering",
                            "experience_years": 10}, document_ids=["DOC-004", "DOC-007"]),

        Entity(id="EMP-006", name="Vikram Singh", entity_type=EntityType.PERSONNEL,
               attributes={"role": "Inspection Engineer", "department": "Inspection",
                            "experience_years": 22, "certification": "API 510, 570, 653"}, document_ids=["DOC-010"]),
    ]

    # =========================================================================
    # REGULATION ENTITIES
    # =========================================================================
    regulations = [
        Entity(id="OISD-116", name="OISD Standard 116 - Fire Protection Facilities", entity_type=EntityType.REGULATION,
               attributes={"category": "Fire Safety", "issuer": "Oil Industry Safety Directorate",
                            "version": "2020", "sections": "7.1, 7.2, 8.3, 9.1",
                            "compliance_status": "Partial", "compliance_score": 78}, document_ids=["DOC-013"]),

        Entity(id="OISD-118", name="OISD Standard 118 - Layout for Oil & Gas Installations", entity_type=EntityType.REGULATION,
               attributes={"category": "Layout & Spacing", "issuer": "Oil Industry Safety Directorate",
                            "compliance_status": "Compliant", "compliance_score": 95}, document_ids=[]),

        Entity(id="OISD-192", name="OISD Standard 192 - Safety Audit Guidelines", entity_type=EntityType.REGULATION,
               attributes={"category": "Safety Audit", "issuer": "Oil Industry Safety Directorate",
                            "last_audit": "2025-12-10", "next_audit": "2026-12-10",
                            "compliance_status": "Compliant", "compliance_score": 88}, document_ids=["DOC-014"]),

        Entity(id="PESO-SMPV", name="PESO - Static & Mobile Pressure Vessel Rules", entity_type=EntityType.REGULATION,
               attributes={"category": "Pressure Vessel Safety", "issuer": "PESO",
                            "compliance_status": "Partial", "compliance_score": 72}, document_ids=[]),

        Entity(id="FA-1948", name="Factories Act 1948 - Sections 7A, 36, 40B", entity_type=EntityType.REGULATION,
               attributes={"category": "Worker Safety & Health", "issuer": "Government of India",
                            "sections": "7A (General duties), 36 (Precautions against fire), 40B (Safety Committee)",
                            "compliance_status": "Partial", "compliance_score": 82}, document_ids=[]),

        Entity(id="IS-2062", name="IS 2062 - Hot Rolled Steel", entity_type=EntityType.REGULATION,
               attributes={"category": "Material Standard", "issuer": "BIS",
                            "compliance_status": "Compliant", "compliance_score": 100}, document_ids=[]),

        Entity(id="CPCB-ENV", name="CPCB Emission Standards for Refineries", entity_type=EntityType.REGULATION,
               attributes={"category": "Environmental", "issuer": "Central Pollution Control Board",
                            "compliance_status": "Compliant", "compliance_score": 90}, document_ids=[]),
    ]

    # =========================================================================
    # PROCESS PARAMETER ENTITIES
    # =========================================================================
    parameters = [
        Entity(id="PARAM-001", name="CDU Feed Temperature", entity_type=EntityType.PROCESS_PARAMETER,
               attributes={"value": "365°C", "unit": "°C", "normal_range": "350-380",
                            "equipment": "V-401", "tag": "TI-4001"}),

        Entity(id="PARAM-002", name="CDU Column Pressure", entity_type=EntityType.PROCESS_PARAMETER,
               attributes={"value": "1.8 bar", "unit": "bar", "normal_range": "1.5-2.2",
                            "equipment": "V-401", "tag": "PI-4002"}),

        Entity(id="PARAM-003", name="P-101 Discharge Pressure", entity_type=EntityType.PROCESS_PARAMETER,
               attributes={"value": "11.5 bar", "unit": "bar", "normal_range": "10-14",
                            "equipment": "P-101", "tag": "PI-1001"}),

        Entity(id="PARAM-004", name="C-201 Vibration Level", entity_type=EntityType.PROCESS_PARAMETER,
               attributes={"value": "8.2 mm/s", "unit": "mm/s", "normal_range": "0-7.1",
                            "alert_threshold": "7.1", "alarm_threshold": "11.2",
                            "equipment": "C-201", "tag": "VT-2001", "status": "Alert"}),

        Entity(id="PARAM-005", name="HE-301 Shell Side ΔP", entity_type=EntityType.PROCESS_PARAMETER,
               attributes={"value": "2.8 bar", "unit": "bar", "normal_range": "0.5-1.5",
                            "design_limit": "3.5", "equipment": "HE-301", "tag": "PDI-3001",
                            "status": "High - Fouling Indicated"}),
    ]

    # =========================================================================
    # FAILURE MODE ENTITIES
    # =========================================================================
    failure_modes = [
        Entity(id="FM-001", name="Bearing Degradation", entity_type=EntityType.FAILURE_MODE,
               attributes={"category": "Mechanical", "equipment_types": ["Pump", "Compressor"],
                            "typical_causes": ["Misalignment", "Inadequate lubrication", "Overloading"],
                            "detection_methods": ["Vibration analysis", "Temperature monitoring"],
                            "occurrence_count": 7}),

        Entity(id="FM-002", name="Heat Exchanger Fouling", entity_type=EntityType.FAILURE_MODE,
               attributes={"category": "Process", "equipment_types": ["Heat Exchanger"],
                            "typical_causes": ["Crude quality variation", "Low flow velocity", "Corrosion products"],
                            "detection_methods": ["ΔP monitoring", "Thermal imaging"],
                            "occurrence_count": 4}),

        Entity(id="FM-003", name="Valve Actuator Failure", entity_type=EntityType.FAILURE_MODE,
               attributes={"category": "Instrumentation", "equipment_types": ["Control Valve"],
                            "typical_causes": ["Air supply issues", "Diaphragm degradation", "Spring fatigue"],
                            "detection_methods": ["Partial Stroke Testing", "Response time monitoring"],
                            "occurrence_count": 3}),

        Entity(id="FM-004", name="Corrosion Under Insulation (CUI)", entity_type=EntityType.FAILURE_MODE,
               attributes={"category": "Structural", "equipment_types": ["Piping", "Vessel"],
                            "typical_causes": ["Moisture ingress", "Damaged insulation", "Operating temp 50-175°C"],
                            "detection_methods": ["Ultrasonic testing", "Radiography"],
                            "occurrence_count": 5}),
    ]

    # =========================================================================
    # LOCATION ENTITIES
    # =========================================================================
    locations = [
        Entity(id="LOC-CDU", name="Crude Distillation Unit", entity_type=EntityType.LOCATION,
               attributes={"area_code": "CDU", "block": "Process Block A"}),
        Entity(id="LOC-NHT", name="Naphtha Hydrotreater", entity_type=EntityType.LOCATION,
               attributes={"area_code": "NHT", "block": "Process Block B"}),
        Entity(id="LOC-HGU", name="Hydrogen Generation Unit", entity_type=EntityType.LOCATION,
               attributes={"area_code": "HGU", "block": "Utilities Block"}),
        Entity(id="LOC-TF", name="Tank Farm", entity_type=EntityType.LOCATION,
               attributes={"area_code": "TF", "block": "Storage Area"}),
    ]

    # =========================================================================
    # DOCUMENT ENTITIES
    # =========================================================================
    documents = [
        Entity(id="DOC-001", name="WO-2025-1847: P-101 Bearing Replacement", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "WORK_ORDER", "date": "2025-11-20",
                            "description": "Replace DE & NDE bearings on P-101. High vibration recorded (9.8 mm/s). Root cause: misalignment post-impeller change in Oct 2025.",
                            "status": "Completed", "cost_inr": 285000}),

        Entity(id="DOC-002", name="SOP-MNT-001: Centrifugal Pump Maintenance Procedure", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "SOP", "version": "Rev 3", "date": "2024-06-15",
                            "description": "Standard operating procedure for preventive and corrective maintenance of centrifugal pumps. Covers alignment, bearing inspection, mechanical seal replacement, and commissioning."}),

        Entity(id="DOC-003", name="IR-2025-042: C-201 High Vibration Incident", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "INCIDENT_REPORT", "date": "2025-08-12",
                            "description": "Compressor C-201 tripped on high vibration (12.5 mm/s). Investigation revealed loose foundation bolts and worn piston rings. Production loss: 18 hours.",
                            "severity": "Major", "production_loss_hours": 18}),

        Entity(id="DOC-004", name="INSP-2026-015: HE-301 Inspection Report", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "INSPECTION_REPORT", "date": "2026-01-10",
                            "description": "Annual inspection of HE-301. Significant fouling on tube side (78% blockage estimated). ΔP increased from design 0.8 bar to current 2.8 bar. Tube bundle cleaning recommended within 30 days.",
                            "inspector": "Vikram Singh", "next_action": "Tube bundle cleaning"}),

        Entity(id="DOC-005", name="RCA-2025-008: P-101 Recurring Seal Failure Analysis", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "MAINTENANCE_RECORD", "date": "2025-06-22",
                            "description": "Root Cause Analysis for 3rd mechanical seal failure on P-101 in 18 months. Root cause identified as shaft runout exceeding 0.05mm tolerance due to coupling misalignment. Corrective action: precision laser alignment during next PM.",
                            "analyst": "Priya Sharma"}),

        Entity(id="DOC-006", name="WO-2026-0234: C-201 Vibration Monitoring System Upgrade", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "WORK_ORDER", "date": "2026-02-15",
                            "description": "Install online vibration monitoring system (Bently Nevada 3500) on C-201. All 4 proximity probes and 2 accelerometers installed. Baseline vibration recorded: 4.2 mm/s.",
                            "status": "Completed", "cost_inr": 1850000}),

        Entity(id="DOC-007", name="MOC-2026-003: HE-301 Chemical Cleaning Procedure", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "SOP", "date": "2026-03-01",
                            "description": "Management of Change document for introducing chemical cleaning (citric acid + inhibitor) as alternative to mechanical cleaning for HE-301. Approved by Process Safety Committee."}),

        Entity(id="DOC-008", name="INSP-2026-022: V-401 Internal Inspection Report", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "INSPECTION_REPORT", "date": "2026-01-15",
                            "description": "Turnaround inspection of atmospheric column V-401. All 42 trays inspected — minor corrosion on trays 3-7 (naphtha draw zone). Wall thickness within limits. Next inspection: Jan 2027.",
                            "result": "Fit for service"}),

        Entity(id="DOC-009", name="PSM-AUD-2025: Process Safety Management Audit Report", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "COMPLIANCE_DOC", "date": "2025-12-10",
                            "description": "Annual OISD-192 safety audit. 3 major observations: (1) ESD valve XV-501 stroke time exceeded target, (2) P&ID not updated for recent MOC, (3) Emergency evacuation drill records incomplete.",
                            "auditor": "External - M/s Safety Systems India"}),

        Entity(id="DOC-010", name="API-653-TK601: Tank Integrity Assessment", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "INSPECTION_REPORT", "date": "2026-04-20",
                            "description": "API 653 assessment of TK-601. Floating roof seal in good condition. Shell plate UT readings satisfactory. Settlement monitoring shows 12mm differential — within acceptable limits.",
                            "inspector": "Vikram Singh", "result": "Fit for continued service"}),

        Entity(id="DOC-011", name="PM-Schedule-2026: Annual Preventive Maintenance Plan", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "MAINTENANCE_RECORD", "date": "2026-01-01",
                            "description": "Annual PM schedule for all critical and high-criticality equipment. Contains 156 planned maintenance activities across CDU, NHT, HGU, and utilities."}),

        Entity(id="DOC-012", name="OEM-Manual-C201: Ingersoll Rand Compressor O&M Manual", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "OEM_MANUAL",
                            "description": "Original Equipment Manufacturer operation and maintenance manual for Model XLE-500 reciprocating compressor. Includes recommended spare parts, maintenance intervals, and troubleshooting guides."}),

        Entity(id="DOC-013", name="OISD-116-Compliance-Matrix: Fire Protection Compliance Status", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "COMPLIANCE_DOC", "date": "2026-05-01",
                            "description": "Clause-by-clause compliance matrix for OISD-116. 78% compliant. Key gaps: (1) Foam system for Tank Farm not tested in 6 months, (2) Fire water ring pressure below 7 kg/cm² at west header, (3) Fire alarm system battery backup <4 hours."}),

        Entity(id="DOC-014", name="Near-Miss Report: Hydrogen Leak at HGU Flange", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "INCIDENT_REPORT", "date": "2026-06-05",
                            "severity": "Near Miss", 
                            "description": "Hydrogen leak detected at C-201 suction flange during operator rounds. Leak rate estimated 0.5 kg/hr. Cause: gasket deterioration. Immediate action: hot bolting performed. Permanent fix: gasket replacement during next opportunity shutdown."}),

        Entity(id="DOC-015", name="Training Record: Emergency Response Drill Q2-2026", entity_type=EntityType.EQUIPMENT,
               attributes={"doc_type": "COMPLIANCE_DOC", "date": "2026-04-15",
                            "description": "Fire and emergency evacuation drill conducted. 142 personnel participated. Assembly time: 8 minutes (target: 5 minutes). Gap identified: Night shift response time needs improvement."}),
    ]

    # =========================================================================
    # CHEMICAL ENTITIES
    # =========================================================================
    chemicals = [
        Entity(id="CHEM-001", name="Hydrogen (H₂)", entity_type=EntityType.CHEMICAL,
               attributes={"hazard_class": "Flammable Gas", "un_number": "UN1049",
                            "usage": "Hydrotreating, Hydrocracking"}),
        Entity(id="CHEM-002", name="Naphtha", entity_type=EntityType.CHEMICAL,
               attributes={"hazard_class": "Flammable Liquid", "un_number": "UN1256",
                            "usage": "Feedstock, Reformer feed"}),
        Entity(id="CHEM-003", name="Hydrogen Sulfide (H₂S)", entity_type=EntityType.CHEMICAL,
               attributes={"hazard_class": "Toxic Gas", "un_number": "UN1053",
                            "exposure_limit": "10 ppm TWA"}),
    ]

    # =========================================================================
    # COMBINE ALL ENTITIES
    # =========================================================================
    all_entities = equipment + personnel + regulations + parameters + failure_modes + locations + documents + chemicals

    # =========================================================================
    # RELATIONSHIPS
    # =========================================================================
    relationships = [
        # Equipment ↔ Location
        Relationship(source_id="P-101", target_id="LOC-CDU", relationship_type="LOCATED_IN", confidence=1.0),
        Relationship(source_id="HE-301", target_id="LOC-CDU", relationship_type="LOCATED_IN", confidence=1.0),
        Relationship(source_id="V-401", target_id="LOC-CDU", relationship_type="LOCATED_IN", confidence=1.0),
        Relationship(source_id="C-201", target_id="LOC-HGU", relationship_type="LOCATED_IN", confidence=1.0),
        Relationship(source_id="P-102", target_id="LOC-NHT", relationship_type="LOCATED_IN", confidence=1.0),
        Relationship(source_id="TK-601", target_id="LOC-TF", relationship_type="LOCATED_IN", confidence=1.0),
        Relationship(source_id="FN-701", target_id="LOC-NHT", relationship_type="LOCATED_IN", confidence=1.0),

        # Equipment ↔ Personnel (manages/maintains)
        Relationship(source_id="EMP-001", target_id="P-101", relationship_type="MANAGES", confidence=1.0),
        Relationship(source_id="EMP-001", target_id="C-201", relationship_type="MANAGES", confidence=1.0),
        Relationship(source_id="EMP-002", target_id="P-101", relationship_type="MAINTAINS", confidence=1.0),
        Relationship(source_id="EMP-002", target_id="C-201", relationship_type="MAINTAINS", confidence=1.0),
        Relationship(source_id="EMP-002", target_id="HE-301", relationship_type="MAINTAINS", confidence=1.0),
        Relationship(source_id="EMP-004", target_id="XV-501", relationship_type="MAINTAINS", confidence=1.0),
        Relationship(source_id="EMP-005", target_id="V-401", relationship_type="MONITORS", confidence=1.0),
        Relationship(source_id="EMP-005", target_id="HE-301", relationship_type="MONITORS", confidence=1.0),
        Relationship(source_id="EMP-006", target_id="TK-601", relationship_type="INSPECTS", confidence=1.0),
        Relationship(source_id="EMP-006", target_id="V-401", relationship_type="INSPECTS", confidence=1.0),
        Relationship(source_id="EMP-003", target_id="XV-501", relationship_type="AUDITS", confidence=1.0),

        # Equipment ↔ Regulation (compliance)
        Relationship(source_id="P-101", target_id="FA-1948", relationship_type="REGULATED_BY", confidence=0.9),
        Relationship(source_id="C-201", target_id="FA-1948", relationship_type="REGULATED_BY", confidence=0.9),
        Relationship(source_id="V-401", target_id="PESO-SMPV", relationship_type="REGULATED_BY", confidence=1.0),
        Relationship(source_id="TK-601", target_id="OISD-116", relationship_type="REGULATED_BY", confidence=1.0),
        Relationship(source_id="TK-601", target_id="OISD-118", relationship_type="REGULATED_BY", confidence=1.0),
        Relationship(source_id="XV-501", target_id="OISD-116", relationship_type="REGULATED_BY", confidence=1.0),
        Relationship(source_id="HE-301", target_id="IS-2062", relationship_type="MATERIAL_SPEC", confidence=1.0),
        Relationship(source_id="V-401", target_id="IS-2062", relationship_type="MATERIAL_SPEC", confidence=1.0),

        # Equipment ↔ Failure Modes
        Relationship(source_id="P-101", target_id="FM-001", relationship_type="SUSCEPTIBLE_TO", confidence=0.9,
                     metadata={"occurrences": 4, "last_occurrence": "2025-11-20"}),
        Relationship(source_id="C-201", target_id="FM-001", relationship_type="SUSCEPTIBLE_TO", confidence=0.85,
                     metadata={"occurrences": 3, "last_occurrence": "2025-08-12"}),
        Relationship(source_id="HE-301", target_id="FM-002", relationship_type="SUSCEPTIBLE_TO", confidence=0.95,
                     metadata={"occurrences": 4, "last_occurrence": "2026-01-10"}),
        Relationship(source_id="XV-501", target_id="FM-003", relationship_type="SUSCEPTIBLE_TO", confidence=0.88,
                     metadata={"occurrences": 2, "last_occurrence": "2025-12-10"}),
        Relationship(source_id="TK-601", target_id="FM-004", relationship_type="SUSCEPTIBLE_TO", confidence=0.7,
                     metadata={"occurrences": 1}),

        # Equipment ↔ Parameters
        Relationship(source_id="V-401", target_id="PARAM-001", relationship_type="HAS_PARAMETER", confidence=1.0),
        Relationship(source_id="V-401", target_id="PARAM-002", relationship_type="HAS_PARAMETER", confidence=1.0),
        Relationship(source_id="P-101", target_id="PARAM-003", relationship_type="HAS_PARAMETER", confidence=1.0),
        Relationship(source_id="C-201", target_id="PARAM-004", relationship_type="HAS_PARAMETER", confidence=1.0),
        Relationship(source_id="HE-301", target_id="PARAM-005", relationship_type="HAS_PARAMETER", confidence=1.0),

        # Equipment ↔ Documents
        Relationship(source_id="P-101", target_id="DOC-001", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="P-101", target_id="DOC-002", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="P-101", target_id="DOC-005", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="C-201", target_id="DOC-003", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="C-201", target_id="DOC-006", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="C-201", target_id="DOC-012", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="HE-301", target_id="DOC-004", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="HE-301", target_id="DOC-007", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="V-401", target_id="DOC-008", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="XV-501", target_id="DOC-009", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="XV-501", target_id="DOC-013", relationship_type="REFERENCED_IN", confidence=1.0),
        Relationship(source_id="TK-601", target_id="DOC-010", relationship_type="REFERENCED_IN", confidence=1.0),

        # Document ↔ Personnel (authored/reviewed)
        Relationship(source_id="DOC-005", target_id="EMP-002", relationship_type="AUTHORED_BY", confidence=1.0),
        Relationship(source_id="DOC-004", target_id="EMP-006", relationship_type="INSPECTED_BY", confidence=1.0),
        Relationship(source_id="DOC-010", target_id="EMP-006", relationship_type="INSPECTED_BY", confidence=1.0),
        Relationship(source_id="DOC-009", target_id="EMP-003", relationship_type="REVIEWED_BY", confidence=1.0),

        # Equipment ↔ Equipment (process connections)
        Relationship(source_id="P-101", target_id="HE-301", relationship_type="FEEDS_INTO", confidence=1.0,
                     metadata={"service": "Crude feed to preheat train"}),
        Relationship(source_id="HE-301", target_id="V-401", relationship_type="FEEDS_INTO", confidence=1.0,
                     metadata={"service": "Heated crude to atmospheric column"}),
        Relationship(source_id="C-201", target_id="P-102", relationship_type="CONNECTED_TO", confidence=0.8,
                     metadata={"service": "Hydrogen supply to NHT"}),

        # Chemical ↔ Equipment
        Relationship(source_id="CHEM-001", target_id="C-201", relationship_type="PROCESSED_BY", confidence=1.0),
        Relationship(source_id="CHEM-002", target_id="V-401", relationship_type="PROCESSED_BY", confidence=1.0),
        Relationship(source_id="CHEM-003", target_id="V-401", relationship_type="PRESENT_IN", confidence=0.9),

        # Incident causal chains
        Relationship(source_id="DOC-003", target_id="FM-001", relationship_type="CAUSED_BY", confidence=0.92),
        Relationship(source_id="DOC-014", target_id="C-201", relationship_type="AFFECTS", confidence=1.0),
        Relationship(source_id="DOC-014", target_id="CHEM-001", relationship_type="INVOLVES", confidence=1.0),
    ]

    # =========================================================================
    # BUILD THE GRAPH
    # =========================================================================
    for entity in all_entities:
        graph_builder.add_entity(entity)

    for rel in relationships:
        graph_builder.add_relationship(rel)

    stats = graph_builder.get_graph_stats()
    print(f"Seed data loaded: {stats['total_nodes']} nodes, {stats['total_edges']} edges")
    print(f"   Equipment: {stats.get('EQUIPMENT', 0)}, Personnel: {stats.get('PERSONNEL', 0)}")
    print(f"   Regulations: {stats.get('REGULATION', 0)}, Parameters: {stats.get('PROCESS_PARAMETER', 0)}")
    print(f"   Failure Modes: {stats.get('FAILURE_MODE', 0)}, Locations: {stats.get('LOCATION', 0)}")
    print(f"   Chemicals: {stats.get('CHEMICAL', 0)}")


if __name__ == "__main__":
    seed_data()
