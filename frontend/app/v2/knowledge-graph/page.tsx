'use client';

import { useState, useEffect, useRef } from 'react';
import dynamic from 'next/dynamic';
import styles from './graph.module.css';

// Dynamically import force graph to avoid SSR issues
const ForceGraph2D = dynamic(() => import('react-force-graph-2d'), { ssr: false });

const getColorForType = (type: string) => {
  switch (type) {
    case 'EQUIPMENT': return '#00d4ff';
    case 'DOCUMENT': return '#7c3aed';
    case 'REGULATION': return '#f59e0b';
    case 'INCIDENT': return '#ef4444';
    case 'PERSONNEL': return '#10b981';
    case 'PROCESS_PARAMETER': return '#8b5cf6';
    case 'LOCATION': return '#06b6d4';
    case 'FAILURE_MODE': return '#f97316';
    default: return '#6b7280';
  }
};

export default function KnowledgeGraphPage() {
  const [dimensions, setDimensions] = useState({ width: 800, height: 600 });
  const [selectedNode, setSelectedNode] = useState<any>(null);
  const [graphData, setGraphData] = useState({ nodes: [], links: [] });
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const containerRef = useRef<HTMLDivElement>(null);
  const fgRef = useRef<any>();

  useEffect(() => {
    // Fetch real graph data from API
    fetch('/api/graph/data')
      .then(res => res.json())
      .then(data => {
        if (data && data.nodes && data.edges) {
          // Format for react-force-graph
          const formattedData = {
            nodes: data.nodes.map((n: any) => ({
              ...n,
              val: n.connections_count ? 10 + (n.connections_count * 2) : 10,
              color: getColorForType(n.type)
            })),
            links: data.edges.map((e: any) => ({
              ...e,
              name: e.type,
              source: e.source,
              target: e.target
            }))
          };
          setGraphData(formattedData as any);
        }
      })
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    if (fgRef.current) {
      fgRef.current.d3Force('charge').strength(-200);
      fgRef.current.d3Force('link').distance(40);
    }
  }, [graphData]);

  useEffect(() => {
    if (containerRef.current) {
      setDimensions({
        width: containerRef.current.clientWidth,
        height: containerRef.current.clientHeight
      });
    }
    
    const handleResize = () => {
      if (containerRef.current) {
        setDimensions({
          width: containerRef.current.clientWidth,
          height: containerRef.current.clientHeight
        });
      }
    };
    
    window.addEventListener('resize', handleResize);
    return () => window.removeEventListener('resize', handleResize);
  }, []);

  const handleNodeClick = (node: any) => {
    setSelectedNode(node);
  };

  return (
    <div className={styles.container} ref={containerRef}>
      <div className={styles.overlay}>
        <div className={`glass-card ${styles.header}`}>
          <h1 className={styles.title}>Knowledge Graph</h1>
          <div className={styles.stats}>
            {loading ? (
              <span>Loading graph data...</span>
            ) : (
              <>
                <span><strong>{graphData.nodes.length}</strong> Entities</span>
                <span><strong>{graphData.links.length}</strong> Relationships</span>
              </>
            )}
          </div>
        </div>
        
        <div className={styles.filters}>
          <div className={styles.filterChip}>
            <div style={{ width: 12, height: 12, borderRadius: '50%', background: '#00d4ff' }}></div> Equipment
          </div>
          <div className={styles.filterChip}>
            <div style={{ width: 12, height: 12, borderRadius: '50%', background: '#7c3aed' }}></div> Documents
          </div>
          <div className={styles.filterChip}>
            <div style={{ width: 12, height: 12, borderRadius: '50%', background: '#f59e0b' }}></div> Regulations
          </div>
          <div className={styles.filterChip}>
            <div style={{ width: 12, height: 12, borderRadius: '50%', background: '#ef4444' }}></div> Incidents
          </div>
          <div style={{ marginLeft: '1rem', display: 'flex', alignItems: 'center' }}>
            <input 
              type="text" 
              placeholder="Search entities..." 
              className="input" 
              style={{ padding: '0.5rem', width: '200px' }}
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
        </div>
      </div>

      <div className={`${styles.sidePanel} ${selectedNode ? styles.open : ''}`}>
        {selectedNode && (
          <>
            <button className={styles.closeBtn} onClick={() => setSelectedNode(null)}>✖</button>
            <div style={{ marginBottom: '1.5rem' }}>
              <span className="badge" style={{ backgroundColor: `${selectedNode.color}20`, color: selectedNode.color, marginBottom: '0.5rem' }}>
                {selectedNode.type}
              </span>
              <h2 style={{ fontSize: '1.5rem', fontWeight: 700 }}>{selectedNode.name || selectedNode.id}</h2>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.875rem' }}>ID: {selectedNode.id}</p>
            </div>
            
            <div style={{ borderTop: '1px solid rgba(255,255,255,0.1)', paddingTop: '1.5rem' }}>
              <h3 style={{ fontSize: '1rem', marginBottom: '1rem' }}>Connected Entities</h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem', maxHeight: '400px', overflowY: 'auto' }}>
                {graphData.links.filter((l: any) => 
                  l.source.id === selectedNode.id || l.target.id === selectedNode.id || 
                  l.source === selectedNode.id || l.target === selectedNode.id
                ).map((link: any, i) => {
                  const isSource = link.source.id === selectedNode.id || link.source === selectedNode.id;
                  const otherNodeId = isSource ? (link.target.id || link.target) : (link.source.id || link.source);
                  const otherNode: any = graphData.nodes.find((n: any) => n.id === otherNodeId);
                  
                  return (
                    <div key={i} className="glow-border" style={{ padding: '0.75rem', background: 'rgba(255,255,255,0.02)', borderRadius: 'var(--radius-sm)', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      <span style={{ color: 'var(--text-secondary)', fontSize: '0.75rem' }}>{isSource ? 'OUT:' : 'IN:'} {link.name}</span>
                      <span style={{ fontWeight: 600 }}>{otherNode?.name || otherNode?.id}</span>
                    </div>
                  );
                })}
              </div>
            </div>
          </>
        )}
      </div>

      {!loading && graphData.nodes.length > 0 && (
        <ForceGraph2D
          ref={fgRef}
          width={dimensions.width}
          height={dimensions.height}
          graphData={graphData}
          nodeLabel={(node: any) => node.name || node.id}
          nodeColor={(node: any) => {
            if (searchQuery && !(node.name || node.id).toLowerCase().includes(searchQuery.toLowerCase())) {
              return '#1f2937'; // Dim non-matching nodes
            }
            return node.color;
          }}
          nodeRelSize={6}
          linkColor={() => 'rgba(255,255,255,0.2)'}
          linkWidth={1.5}
          linkDirectionalArrowLength={3.5}
          linkDirectionalArrowRelPos={1}
          onNodeClick={handleNodeClick}
          backgroundColor="#0a0e1a"
          cooldownTicks={100}
          onEngineStop={() => {
            if (fgRef.current) {
              fgRef.current.zoomToFit(400, 50);
            }
          }}
          // Adjust physics for a tighter, more structured layout
          d3VelocityDecay={0.3}
        />
      )}
    </div>
  );
}

