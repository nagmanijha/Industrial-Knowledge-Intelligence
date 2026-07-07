"""
NEXUS IQ — Knowledge Graph Builder using NetworkX
Maintains an in-memory directed graph of industrial entities and relationships.
"""
import networkx as nx
from typing import List, Dict, Any, Optional, Set
from app.models.entity import Entity, Relationship, KnowledgeGraphData


class KnowledgeGraphBuilder:
    def __init__(self):
        self.graph = nx.DiGraph()
        self._entities: Dict[str, Entity] = {}

    def add_entity(self, entity: Entity):
        """Add a single entity as a node to the graph."""
        self._entities[entity.id] = entity
        self.graph.add_node(
            entity.id,
            name=entity.name,
            type=entity.entity_type.value if hasattr(entity.entity_type, 'value') else str(entity.entity_type),
            attributes=entity.attributes,
            document_ids=entity.document_ids
        )

    def add_relationship(self, rel: Relationship):
        """Add a relationship as an edge to the graph."""
        self.graph.add_edge(
            rel.source_id,
            rel.target_id,
            type=rel.relationship_type,
            confidence=rel.confidence,
            metadata=rel.metadata
        )

    def add_document(self, document_id: str, entities: List[Entity], relationships: List[Relationship]):
        """Legacy method: add entities and relationships from a document."""
        for entity in entities:
            self.add_entity(entity)
        for rel in relationships:
            self.add_relationship(rel)

    def get_entity(self, entity_id: str) -> Optional[Dict[str, Any]]:
        """Get full entity details."""
        if not self.graph.has_node(entity_id):
            return None
        data = dict(self.graph.nodes[entity_id])
        data["id"] = entity_id
        # Add connected entities
        data["connections"] = []
        for _, target, edge_data in self.graph.out_edges(entity_id, data=True):
            target_data = dict(self.graph.nodes.get(target, {}))
            data["connections"].append({
                "target_id": target,
                "target_name": target_data.get("name", target),
                "target_type": target_data.get("type", "UNKNOWN"),
                "relationship": edge_data.get("type", "RELATED_TO"),
                "confidence": edge_data.get("confidence", 1.0)
            })
        for source, _, edge_data in self.graph.in_edges(entity_id, data=True):
            source_data = dict(self.graph.nodes.get(source, {}))
            data["connections"].append({
                "target_id": source,
                "target_name": source_data.get("name", source),
                "target_type": source_data.get("type", "UNKNOWN"),
                "relationship": edge_data.get("type", "RELATED_TO") + " (incoming)",
                "confidence": edge_data.get("confidence", 1.0)
            })
        return data

    def get_equipment_history(self, equipment_id: str) -> List[Dict[str, Any]]:
        """Get all documents and events related to an equipment."""
        if not self.graph.has_node(equipment_id):
            return []
        history = []
        # Get all connected nodes
        for _, target, data in self.graph.out_edges(equipment_id, data=True):
            target_node = dict(self.graph.nodes.get(target, {}))
            history.append({
                "entity_id": target,
                "name": target_node.get("name", target),
                "type": target_node.get("type", "UNKNOWN"),
                "relationship": data.get("type", "RELATED"),
                "attributes": target_node.get("attributes", {})
            })
        for source, _, data in self.graph.in_edges(equipment_id, data=True):
            source_node = dict(self.graph.nodes.get(source, {}))
            history.append({
                "entity_id": source,
                "name": source_node.get("name", source),
                "type": source_node.get("type", "UNKNOWN"),
                "relationship": data.get("type", "RELATED") + " (by)",
                "attributes": source_node.get("attributes", {})
            })
        return history

    def get_entity_neighbors(self, entity_id: str, depth: int = 2) -> Dict[str, Any]:
        """Get neighbors up to a given depth for visualization."""
        if not self.graph.has_node(entity_id):
            return {"nodes": [], "edges": []}

        visited: Set[str] = set()
        nodes = []
        edges = []
        queue = [(entity_id, 0)]
        visited.add(entity_id)

        while queue:
            current, current_depth = queue.pop(0)
            node_data = dict(self.graph.nodes[current])
            nodes.append({"id": current, **node_data})

            if current_depth < depth:
                # Outgoing edges
                for _, neighbor, edge_data in self.graph.out_edges(current, data=True):
                    edges.append({"source": current, "target": neighbor, **edge_data})
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, current_depth + 1))
                # Incoming edges
                for neighbor, _, edge_data in self.graph.in_edges(current, data=True):
                    edges.append({"source": neighbor, "target": current, **edge_data})
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, current_depth + 1))

        return {"nodes": nodes, "edges": edges}

    def get_graph_data(self) -> KnowledgeGraphData:
        """Serialize the full graph for frontend visualization."""
        nodes = []
        for node, data in self.graph.nodes(data=True):
            node_dict = {"id": node}
            node_dict.update(data)
            # Calculate node size based on connection count
            node_dict["connections_count"] = self.graph.degree(node)
            nodes.append(node_dict)

        edges = []
        for u, v, data in self.graph.edges(data=True):
            edge_dict = {"source": u, "target": v}
            edge_dict.update({k: v for k, v in data.items() if k != "metadata"})
            edges.append(edge_dict)

        return KnowledgeGraphData(nodes=nodes, edges=edges)

    def get_graph_stats(self) -> Dict[str, Any]:
        """Get comprehensive graph statistics."""
        stats = {
            "total_nodes": self.graph.number_of_nodes(),
            "total_edges": self.graph.number_of_edges(),
        }
        # Count by entity type
        type_counts: Dict[str, int] = {}
        for _, data in self.graph.nodes(data=True):
            entity_type = data.get("type", "UNKNOWN")
            type_counts[entity_type] = type_counts.get(entity_type, 0) + 1
        stats.update(type_counts)

        # Count by relationship type
        rel_counts: Dict[str, int] = {}
        for _, _, data in self.graph.edges(data=True):
            rel_type = data.get("type", "UNKNOWN")
            rel_counts[rel_type] = rel_counts.get(rel_type, 0) + 1
        stats["relationship_types"] = rel_counts

        return stats

    def search_entities(self, query: str, entity_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Search entities by name or attributes."""
        results = []
        query_lower = query.lower()
        for node, data in self.graph.nodes(data=True):
            if entity_type and data.get("type") != entity_type:
                continue
            name = data.get("name", node).lower()
            node_id = node.lower()
            attrs_str = str(data.get("attributes", {})).lower()
            if query_lower in name or query_lower in node_id or query_lower in attrs_str:
                results.append({"id": node, **data, "connections_count": self.graph.degree(node)})
        return results

    def find_path(self, source_id: str, target_id: str) -> List[Dict[str, Any]]:
        """Find shortest path between two entities."""
        if not self.graph.has_node(source_id) or not self.graph.has_node(target_id):
            return []
        try:
            undirected = self.graph.to_undirected()
            path = nx.shortest_path(undirected, source_id, target_id)
            result = []
            for node_id in path:
                data = dict(self.graph.nodes[node_id])
                result.append({"id": node_id, **data})
            return result
        except nx.NetworkXNoPath:
            return []

    def get_entities_by_type(self, entity_type: str) -> List[Dict[str, Any]]:
        """Get all entities of a specific type."""
        results = []
        for node, data in self.graph.nodes(data=True):
            if data.get("type") == entity_type:
                results.append({"id": node, **data, "connections_count": self.graph.degree(node)})
        return results


# Global singleton instance
graph_builder = KnowledgeGraphBuilder()
