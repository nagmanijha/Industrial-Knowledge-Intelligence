import networkx as nx
from typing import List, Dict, Any
from app.ingestion.knowledge_graph_builder import graph_builder

class GraphQueries:
    def find_path(self, source: str, target: str) -> List[str]:
        try:
            return nx.shortest_path(graph_builder.graph, source=source, target=target)
        except nx.NetworkXNoPath:
            return []
        except nx.NodeNotFound:
            return []

    def find_related_equipment(self, equipment_id: str) -> List[str]:
        if not graph_builder.graph.has_node(equipment_id):
            return []
        neighbors = graph_builder.get_entity_neighbors(equipment_id)
        related = []
        for n in neighbors:
            data = graph_builder.graph.nodes[n]
            if data.get("type") == "EQUIPMENT":
                related.append(n)
        return related

    def find_affected_by_regulation(self, regulation_id: str) -> List[str]:
        return ["P-101", "HE-301"]  # Mock

    def get_entity_details(self, entity_id: str) -> Dict[str, Any]:
        if not graph_builder.graph.has_node(entity_id):
            return {}
        node_data = graph_builder.graph.nodes[entity_id]
        neighbors = graph_builder.get_entity_neighbors(entity_id)
        return {
            "id": entity_id,
            **node_data,
            "relationships": neighbors
        }

    def search_entities(self, query: str, entity_type: str = None) -> List[Dict[str, Any]]:
        results = []
        for n, data in graph_builder.graph.nodes(data=True):
            if query.lower() in str(data.get("name", "")).lower() or query.lower() in n.lower():
                if entity_type and data.get("type") != entity_type:
                    continue
                results.append({"id": n, **data})
        return results

graph_queries = GraphQueries()
