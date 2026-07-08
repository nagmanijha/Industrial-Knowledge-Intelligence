'use client';

import ComplianceGauge from '@/components/ui/ComplianceGauge';
import { FileText, CheckCircle, AlertTriangle, XCircle } from 'lucide-react';
import styles from './compliance.module.css';

const regData = [
  { name: 'OISD-116', score: 92, gaps: 2 },
  { name: 'Factory Act', score: 98, gaps: 0 },
  { name: 'PESO', score: 85, gaps: 4 },
  { name: 'Environmental', score: 100, gaps: 0 },
];

const gaps = [
  { id: 1, reg: 'PESO', section: 'Sec 4.2', desc: 'Storage tank secondary containment capacity deficit', severity: 'High', eq: 'T-301', rec: 'Install additional bund wall' },
  { id: 2, reg: 'OISD-116', section: 'Ch 5.1', desc: 'Fire water pump testing log missing for Q3', severity: 'Medium', eq: 'FWP-01', rec: 'Upload missing logs or retest' },
  { id: 3, reg: 'PESO', section: 'Sec 8.1', desc: 'Earthing pit resistance > 1 ohm', severity: 'Critical', eq: 'Substation-A', rec: 'Chemically treat earthing pit' },
  { id: 4, reg: 'OISD-116', section: 'Ch 6.3', desc: 'Gas detector calibration overdue', severity: 'Medium', eq: 'GD-201', rec: 'Schedule immediate calibration' },
];

export default function CompliancePage() {
  return (
    <div className={`${styles.container} fade-in`}>
      <header className={styles.header}>
        <div>
          <h1 className={styles.title}>Regulatory <span className="gradient-text">Compliance</span></h1>
          <p style={{ color: 'var(--text-secondary)' }}>Automated gap analysis across statutory frameworks</p>
        </div>
        <button className="btn-primary" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <FileText size={18} /> Generate Audit Report
        </button>
      </header>

      <div className={styles.topSection}>
        <div className={`glass-card ${styles.gaugeContainer}`}>
          <ComplianceGauge score={94} size={220} label="Plant Readiness" />
        </div>

        <div className={styles.regCardGrid}>
          {regData.map(reg => (
            <div key={reg.name} className={`glass-card ${styles.regCard}`}>
              <h3 style={{ fontSize: '1.1rem', marginBottom: '1rem' }}>{reg.name}</h3>
              <div style={{ display: 'flex', alignItems: 'flex-end', gap: '0.5rem', marginBottom: '1rem', marginTop: 'auto' }}>
                <span style={{ fontSize: '2rem', fontWeight: 800, color: reg.score === 100 ? 'var(--accent-green)' : reg.score > 90 ? 'var(--accent-cyan)' : 'var(--accent-orange)' }}>
                  {reg.score}%
                </span>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: '1px solid rgba(255,255,255,0.1)', paddingTop: '0.75rem' }}>
                <span style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>Identified Gaps:</span>
                <span className={`badge ${reg.gaps === 0 ? 'green' : 'orange'}`}>{reg.gaps}</span>
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className={styles.twoCols}>
        <div>
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1rem' }}>Active Compliance Gaps</h2>
          <div className={styles.tableContainer}>
            <table className={styles.table}>
              <thead>
                <tr>
                  <th>Regulation</th>
                  <th>Description</th>
                  <th>Severity</th>
                  <th>Equipment</th>
                </tr>
              </thead>
              <tbody>
                {gaps.map(gap => (
                  <tr key={gap.id}>
                    <td>
                      <span style={{ fontWeight: 600 }}>{gap.reg}</span>
                      <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>{gap.section}</div>
                    </td>
                    <td>
                      <div style={{ marginBottom: '0.25rem' }}>{gap.desc}</div>
                      <div style={{ fontSize: '0.75rem', color: 'var(--accent-cyan)' }}>AI Rec: {gap.rec}</div>
                    </td>
                    <td>
                      <span className={`badge ${gap.severity === 'Critical' ? 'red' : gap.severity === 'High' ? 'orange' : 'cyan'}`}>
                        {gap.severity}
                      </span>
                    </td>
                    <td>{gap.eq}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div>
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1rem' }}>Audit Readiness Tracker</h2>
          <div className="glass-card">
            <ul style={{ listStyle: 'none', display: 'flex', flexDirection: 'column', gap: '1rem' }}>
              <li style={{ display: 'flex', alignItems: 'flex-start', gap: '1rem' }}>
                <CheckCircle size={20} color="var(--accent-green)" />
                <div>
                  <div style={{ fontWeight: 600 }}>Annual Maintenance Logs</div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>All 12 months present and signed.</div>
                </div>
              </li>
              <li style={{ display: 'flex', alignItems: 'flex-start', gap: '1rem' }}>
                <CheckCircle size={20} color="var(--accent-green)" />
                <div>
                  <div style={{ fontWeight: 600 }}>Safety Training Certificates</div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>100% workforce compliance.</div>
                </div>
              </li>
              <li style={{ display: 'flex', alignItems: 'flex-start', gap: '1rem' }}>
                <AlertTriangle size={20} color="var(--accent-orange)" />
                <div>
                  <div style={{ fontWeight: 600 }}>Emissions Report Q3</div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>Missing SO2 readings for Sept 12-14.</div>
                  <button className="btn-ghost" style={{ fontSize: '0.75rem', padding: '0.25rem 0', color: 'var(--accent-cyan)', marginTop: '0.25rem' }}>Upload Missing Data</button>
                </div>
              </li>
              <li style={{ display: 'flex', alignItems: 'flex-start', gap: '1rem' }}>
                <XCircle size={20} color="var(--accent-red)" />
                <div>
                  <div style={{ fontWeight: 600 }}>PESO License Renewal</div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>Expiring in 45 days. Application not filed.</div>
                </div>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}

