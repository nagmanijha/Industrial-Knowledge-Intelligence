'use client';

import { useState } from 'react';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import styles from './maintenance.module.css';

const equipmentList = [
  { id: 'P-101', name: 'Centrifugal Pump Main', health: 92, status: 'Operational', lastMaint: '2024-06-15' },
  { id: 'C-201', name: 'Gas Compressor', health: 65, status: 'Warning', lastMaint: '2024-03-10' },
  { id: 'T-301', name: 'Storage Tank', health: 45, status: 'Critical', lastMaint: '2023-11-05' },
  { id: 'V-401', name: 'Pressure Vessel', health: 88, status: 'Operational', lastMaint: '2024-05-20' }
];

const healthTrend = [
  { day: 'Mon', score: 95 }, { day: 'Tue', score: 93 }, { day: 'Wed', score: 90 },
  { day: 'Thu', score: 88 }, { day: 'Fri', score: 85 }, { day: 'Sat', score: 75 }, { day: 'Sun', score: 65 }
];

export default function MaintenancePage() {
  const [selectedEq, setSelectedEq] = useState(equipmentList[1]); // Default to warning eq
  const [isGenerating, setIsGenerating] = useState(false);

  const getHealthColor = (health: number) => {
    if (health > 80) return 'var(--accent-green)';
    if (health > 60) return 'var(--accent-orange)';
    return 'var(--accent-red)';
  };

  return (
    <div className={`${styles.container} fade-in`}>
      <header className={styles.header}>
        <h1 className={styles.title}>Predictive <span className="gradient-text">Maintenance</span></h1>
        <p style={{ color: 'var(--text-secondary)' }}>Predictive health and RCA generation</p>
      </header>

      <div className={styles.grid}>
        <div>
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1rem' }}>Equipment Fleet</h2>
          <div className={styles.equipmentGrid}>
            {equipmentList.map(eq => (
              <div 
                key={eq.id} 
                className={`glass-card ${styles.equipmentCard}`}
                style={{ borderColor: selectedEq.id === eq.id ? 'var(--accent-cyan)' : '' }}
                onClick={() => setSelectedEq(eq)}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <span style={{ fontWeight: 700 }}>{eq.id}</span>
                  <span className={`badge ${eq.status === 'Operational' ? 'green' : eq.status === 'Warning' ? 'orange' : 'red'}`}>
                    {eq.status}
                  </span>
                </div>
                <p style={{ color: 'var(--text-secondary)', fontSize: '0.875rem', marginBottom: '1.5rem' }}>{eq.name}</p>
                
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <div style={{ flex: 1, height: '6px', background: 'var(--bg-secondary)', borderRadius: '3px', overflow: 'hidden' }}>
                    <div style={{ width: `${eq.health}%`, height: '100%', background: getHealthColor(eq.health) }}></div>
                  </div>
                  <span style={{ fontSize: '0.875rem', fontWeight: 600, color: getHealthColor(eq.health) }}>{eq.health}%</span>
                </div>
                <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginTop: '1rem' }}>Last Maint: {eq.lastMaint}</p>
              </div>
            ))}
          </div>

          {selectedEq && (
            <div className="glass-card slide-up">
              <h2 style={{ fontSize: '1.5rem', marginBottom: '1rem' }}>{selectedEq.id} - Details & Trends</h2>
              
              <div style={{ height: '300px', width: '100%' }}>
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={healthTrend}>
                    <XAxis dataKey="day" stroke="#6b7280" />
                    <YAxis stroke="#6b7280" domain={[0, 100]} />
                    <Tooltip contentStyle={{ backgroundColor: 'var(--bg-secondary)', borderColor: 'var(--accent-cyan)' }} />
                    <Line type="monotone" dataKey="score" stroke={getHealthColor(selectedEq.health)} strokeWidth={3} dot={{ r: 4 }} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>
          )}
        </div>

        <div className={styles.aiPanel}>
          <div className="glass-card">
            <h2 style={{ fontSize: '1.25rem', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <span className="pulse-glow" style={{ width: 10, height: 10, borderRadius: '50%', background: 'var(--accent-purple)' }}></span>
              Recommendations
            </h2>
            
            <div className={styles.recommendationCard}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span className="badge red">Critical</span>
                <span style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>T-301</span>
              </div>
              <p style={{ fontWeight: 600, marginBottom: '0.5rem' }}>Inspect Wall Thickness</p>
              <p style={{ fontSize: '0.875rem', color: 'var(--text-secondary)' }}>Corrosion rate indicates minimum thickness will be breached in 14 days.</p>
            </div>
            
            <div className={styles.recommendationCard} style={{ marginTop: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span className="badge orange">Warning</span>
                <span style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>C-201</span>
              </div>
              <p style={{ fontWeight: 600, marginBottom: '0.5rem' }}>Replace Outboard Bearing</p>
              <p style={{ fontSize: '0.875rem', color: 'var(--text-secondary)' }}>Vibration anomaly detected matching historical failure pattern.</p>
            </div>
          </div>

          <div className={styles.rcaGenerator}>
            <div className={styles.rcaInner}>
              <h2 style={{ fontSize: '1.25rem', marginBottom: '1rem' }}>Generate RCA Report</h2>
              <p style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', marginBottom: '1rem' }}>
                Use Copilot AI to synthesize an RCA based on historical data and SOPs.
              </p>
              
              <div style={{ marginBottom: '1rem' }}>
                <label style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>Equipment</label>
                <select className="input" style={{ marginTop: '0.25rem' }}>
                  <option>C-201 (Gas Compressor)</option>
                  <option>T-301 (Storage Tank)</option>
                </select>
              </div>
              
              <div style={{ marginBottom: '1.5rem' }}>
                <label style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>Issue Description</label>
                <textarea className="textarea" rows={3} style={{ marginTop: '0.25rem' }} defaultValue="High vibration on outboard bearing during startup sequence."></textarea>
              </div>
              
              <button 
                className="btn-primary" 
                style={{ width: '100%' }}
                onClick={() => { setIsGenerating(true); setTimeout(() => setIsGenerating(false), 2000); }}
                disabled={isGenerating}
              >
                {isGenerating ? 'Analyzing...' : 'Generate RCA'}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

