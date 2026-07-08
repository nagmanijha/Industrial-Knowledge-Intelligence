'use client';

import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

interface Source {
  title: string;
  type: string;
  relevance: number;
}

interface ChatMessageProps {
  message: {
    role: 'user' | 'ai';
    content: string;
    sources?: Source[];
    confidence?: number;
    suggested_questions?: string[];
  };
  onSuggestedClick?: (q: string) => void;
}

export default function ChatMessage({ message, onSuggestedClick }: ChatMessageProps) {
  const isAi = message.role === 'ai';

  return (
    <div style={{
      display: 'flex',
      flexDirection: 'column',
      alignItems: isAi ? 'flex-start' : 'flex-end',
      margin: '1.5rem 0',
      width: '100%',
    }}>
      <div 
        className={isAi ? 'glass-card' : ''}
        style={{
          maxWidth: '85%',
          padding: isAi ? '1.5rem' : '1rem 1.5rem',
          background: isAi ? 'var(--bg-card)' : 'rgba(37, 99, 235, 0.15)',
          border: isAi ? '1px solid rgba(255,255,255,0.05)' : '1px solid rgba(37, 99, 235, 0.3)',
          borderRadius: isAi ? 'var(--radius-lg) var(--radius-lg) var(--radius-lg) 0' : 'var(--radius-lg) var(--radius-lg) 0 var(--radius-lg)',
          color: 'var(--text-primary)',
          fontSize: '0.95rem',
          lineHeight: '1.6',
        }}
      >
        <div style={{ marginBottom: isAi && message.sources ? '1.5rem' : 0 }}>
          {isAi ? (
            <ReactMarkdown
              remarkPlugins={[remarkGfm]}
              components={{
                p: ({node, ...props}) => <p style={{ marginBottom: '1em' }} {...props} />,
                ul: ({node, ...props}) => <ul style={{ margin: '0 0 1em 1.5em', listStyleType: 'disc' }} {...props} />,
                ol: ({node, ...props}) => <ol style={{ margin: '0 0 1em 1.5em', listStyleType: 'decimal' }} {...props} />,
                li: ({node, ...props}) => <li style={{ marginBottom: '0.5em' }} {...props} />,
                code: ({node, ...props}) => <code style={{ background: 'rgba(0,0,0,0.3)', padding: '0.2em 0.4em', borderRadius: '4px', fontSize: '0.85em' }} {...props} />,
                table: ({node, ...props}) => <div style={{ overflowX: 'auto', marginBottom: '1rem' }}><table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '0.85rem' }} {...props} /></div>,
                th: ({node, ...props}) => <th style={{ padding: '0.75rem', borderBottom: '1px solid rgba(255,255,255,0.1)', textAlign: 'left', fontWeight: 600, color: 'var(--accent-cyan)' }} {...props} />,
                td: ({node, ...props}) => <td style={{ padding: '0.75rem', borderBottom: '1px solid rgba(255,255,255,0.05)' }} {...props} />
              }}
            >
              {message.content}
            </ReactMarkdown>
          ) : (
            message.content
          )}
        </div>

        {isAi && message.confidence && (
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1rem' }}>
            <span style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>Confidence Score:</span>
            <div className={`badge ${message.confidence > 80 ? 'green' : message.confidence > 60 ? 'orange' : 'red'}`}>
              {message.confidence}%
            </div>
          </div>
        )}

        {isAi && message.sources && message.sources.length > 0 && (
          <div style={{ borderTop: '1px solid rgba(255,255,255,0.1)', paddingTop: '1rem', marginTop: '1rem' }}>
            <p style={{ fontSize: '0.75rem', color: 'var(--text-secondary)', marginBottom: '0.5rem' }}>Sources</p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              {message.sources.map((s, i) => (
                <div key={i} style={{ 
                  background: 'rgba(255,255,255,0.05)', 
                  border: '1px solid rgba(255,255,255,0.1)',
                  padding: '0.5rem',
                  borderRadius: 'var(--radius-sm)',
                  display: 'flex',
                  alignItems: 'center',
                  gap: '0.5rem',
                  fontSize: '0.75rem',
                  cursor: 'pointer'
                }} className="glow-border">
                  <span className="badge" style={{ padding: '0.1rem 0.3rem', background: 'rgba(37, 99, 235, 0.2)', color: 'var(--accent-cyan)' }}>{s.type}</span>
                  <span style={{ color: 'var(--text-primary)' }}>{s.title}</span>
                  <span style={{ color: 'var(--accent-cyan)', fontWeight: 600 }}>{s.relevance}%</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {isAi && message.suggested_questions && message.suggested_questions.length > 0 && (
          <div style={{ borderTop: '1px solid rgba(255,255,255,0.1)', paddingTop: '1rem', marginTop: '1rem' }}>
            <p style={{ fontSize: '0.75rem', color: 'var(--text-secondary)', marginBottom: '0.5rem' }}>Suggested Follow-ups</p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              {message.suggested_questions.map((q, i) => (
                <button 
                  key={i} 
                  className="btn-secondary"
                  style={{ fontSize: '0.75rem', borderRadius: 'var(--radius-xl)' }}
                  onClick={() => onSuggestedClick?.(q)}
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}


