'use client';

interface DocumentCardProps {
  document: {
    title: string;
    type: string;
    date: string;
    entity_count: number;
  };
  onClick?: () => void;
}

export default function DocumentCard({ document, onClick }: DocumentCardProps) {
  const getTypeColor = () => {
    switch(document.type.toLowerCase()) {
      case 'maintenance': return 'cyan';
      case 'sop': return 'purple';
      case 'inspection': return 'green';
      case 'incident': return 'red';
      case 'compliance': return 'orange';
      default: return 'cyan';
    }
  };

  return (
    <div 
      className="glass-card glow-border" 
      style={{ cursor: 'pointer', transition: 'all var(--transition-fast)', display: 'flex', flexDirection: 'column', gap: '1rem' }}
      onClick={onClick}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <span className={`badge ${getTypeColor()}`}>{document.type}</span>
        <span style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>{document.date}</span>
      </div>
      
      <h3 style={{ margin: 0, fontSize: '1.1rem', fontWeight: 600, color: 'var(--text-primary)', lineHeight: 1.4 }}>
        {document.title}
      </h3>
      
      <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginTop: 'auto', paddingTop: '1rem', borderTop: '1px solid rgba(255,255,255,0.1)' }}>
        <span style={{ fontSize: '1.2rem' }}>🔗</span>
        <span style={{ fontSize: '0.875rem', color: 'var(--text-secondary)' }}>
          <strong style={{ color: 'var(--accent-cyan)' }}>{document.entity_count}</strong> entities extracted
        </span>
      </div>
    </div>
  );
}

