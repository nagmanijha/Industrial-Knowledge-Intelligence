import uuid
import re
import json
from typing import List
from app.models.entity import Entity, EntityType, Relationship
from config import settings
import google.generativeai as genai

class EntityExtractor:
    def __init__(self):
        if settings.GOOGLE_API_KEY:
            genai.configure(api_key=settings.GOOGLE_API_KEY)
            self.model = genai.GenerativeModel("gemini-1.5-flash")
        else:
            self.model = None

    def extract_entities(self, text: str, doc_type: str) -> List[Entity]:
        if not self.model or len(text.strip()) < 50:
            return self._mock_extract(text)
            
        prompt = f"""
        Extract key industrial entities from the following text. 
        Focus on: EQUIPMENT (like pumps, valves, e.g., P-101), PROCESS_PARAMETER (like temperature, pressure), REGULATION (like OISD, Factory Act), INCIDENT, LOCATION.
        Return ONLY a JSON array of objects. Each object should have:
        - name (string)
        - entity_type (string, one of: EQUIPMENT, PROCESS_PARAMETER, REGULATION, INCIDENT, LOCATION)
        - confidence (float between 0 and 1)

        Text:
        {text[:4000]}
        """
        try:
            response = self.model.generate_content(prompt)
            json_str = response.text
            if "```json" in json_str:
                json_str = json_str.split("```json")[1].split("```")[0]
            elif "```" in json_str:
                json_str = json_str.split("```")[1].split("```")[0]
            
            data = json.loads(json_str.strip())
            entities = []
            for item in data:
                entities.append(Entity(
                    id=str(uuid.uuid4()),
                    name=item.get("name"),
                    entity_type=item.get("entity_type", "EQUIPMENT"),
                    attributes={"confidence": item.get("confidence", 0.9)}
                ))
            return entities
        except Exception as e:
            print(f"Gemini Extraction error: {e}")
            return self._mock_extract(text)

    def extract_relationships(self, entities: List[Entity], text: str) -> List[Relationship]:
        relationships = []
        for i in range(len(entities)-1):
            relationships.append(Relationship(
                source_id=entities[i].id,
                target_id=entities[i+1].id,
                relationship_type="RELATED_TO",
                confidence=0.7
            ))
        return relationships

    def _mock_extract(self, text: str) -> List[Entity]:
        entities = []
        equipment_matches = re.findall(r'([A-Z]{1,2}-\d{3,4})', text)
        for match in set(equipment_matches):
            entities.append(Entity(
                id=str(uuid.uuid4()),
                name=match,
                entity_type=EntityType.EQUIPMENT,
                attributes={"confidence": 0.9}
            ))
        return entities

extractor = EntityExtractor()
