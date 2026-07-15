'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useState } from 'react';
import { LayoutDashboard, MessageSquare, FileText, Link as LinkIcon, Wrench, CheckCircle } from 'lucide-react';

export default function V2Sidebar() {
  const pathname = usePathname();
  const [isOpen, setIsOpen] = useState(true);

  const links = [
    { name: 'Dashboard (v2)', href: '/v2/dashboard', icon: <LayoutDashboard size={20} /> },
    { name: 'Copilot (v2)', href: '/v2/copilot', icon: <MessageSquare size={20} /> },
    { name: 'Documents (Live)', href: '/v2/documents', icon: <FileText size={20} /> },
    { name: 'Knowledge Graph', href: '/v2/knowledge-graph', icon: <LinkIcon size={20} /> },
    { name: 'Maintenance (Live)', href: '/v2/maintenance', icon: <Wrench size={20} /> },
    { name: 'Compliance', href: '/v2/compliance', icon: <CheckCircle size={20} /> },
  ];

  return (
    <aside 
      style={{
        width: isOpen ? '260px' : '80px',
        background: 'rgba(37, 99, 235, 0.05)',
        backdropFilter: 'blur(20px)',
        borderRight: '1px solid rgba(255,255,255,0.1)',
        display: 'flex',
        flexDirection: 'column',
        transition: 'width 250ms ease',
        zIndex: 50
      }}
    >
      <div style={{ padding: '1.5rem', display: 'flex', alignItems: 'center', justifyContent: isOpen ? 'space-between' : 'center' }}>
        {isOpen && (
          <h1 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 800 }}>
            <span style={{ color: 'var(--accent-blue)' }}>NEXUS IQ </span>
            <span className="badge blue" style={{ fontSize: '0.75rem', verticalAlign: 'middle' }}>V2</span>
          </h1>
        )}
        <button 
          onClick={() => setIsOpen(!isOpen)}
          className="btn-ghost"
          style={{ padding: '0.25rem', fontSize: '0.75rem' }}
        >
          {isOpen ? '◀' : '▶'}
        </button>
      </div>

      <nav style={{ flex: 1, padding: '1rem', display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
        {links.map((link) => {
          const isActive = pathname === link.href;
          return (
            <Link 
              key={link.name} 
              href={link.href}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: '1rem',
                padding: '0.75rem 1rem',
                borderRadius: 'var(--radius-md)',
                textDecoration: 'none',
                color: isActive ? 'var(--accent-cyan)' : 'var(--text-secondary)',
                background: isActive ? 'rgba(0, 212, 255, 0.1)' : 'transparent',
                transition: 'all var(--transition-fast)',
                justifyContent: isOpen ? 'flex-start' : 'center',
                border: isActive ? '1px solid rgba(0, 212, 255, 0.2)' : '1px solid transparent'
              }}
              className="glow-border"
            >
              <span style={{ fontSize: '1.25rem' }}>{link.icon}</span>
              {isOpen && <span style={{ fontWeight: isActive ? 600 : 400 }}>{link.name}</span>}
            </Link>
          );
        })}
      </nav>

      <div style={{ padding: '1.5rem', borderTop: '1px solid rgba(255,255,255,0.1)', display: 'flex', alignItems: 'center', gap: '0.75rem', justifyContent: isOpen ? 'flex-start' : 'center' }}>
        <div style={{ width: 10, height: 10, borderRadius: '50%', background: 'var(--accent-blue)', boxShadow: '0 0 10px var(--accent-blue)' }} className="pulse-glow" />
        {isOpen && <span style={{ fontSize: '0.875rem', color: 'var(--text-secondary)' }}>V2 Production API</span>}
      </div>
    </aside>
  );
}



