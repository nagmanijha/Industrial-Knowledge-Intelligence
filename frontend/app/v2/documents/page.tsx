'use client';

import { useState } from 'react';
import DocumentCard from '@/components/ui/DocumentCard';
import { UploadCloud } from 'lucide-react';
import styles from './documents.module.css';

const mockDocs = [
  { id: 1, title: 'OISD-116 Fire Protection Facilities for Petroleum Refineries', type: 'Compliance', date: '2023-10-15', entity_count: 342 },
  { id: 2, title: 'Centrifugal Pump P-101 Maintenance Manual', type: 'Maintenance', date: '2023-11-02', entity_count: 128 },
  { id: 3, title: 'SOP-OP-402: Start-up Procedure for Compressor C-201', type: 'SOP', date: '2023-09-20', entity_count: 85 },
  { id: 4, title: 'Incident Report IR-2024-001: Bearing Failure', type: 'Incident', date: '2024-01-12', entity_count: 45 },
  { id: 5, title: 'Quarterly Inspection Report Q4-2023', type: 'Inspection', date: '2023-12-30', entity_count: 210 },
  { id: 6, title: 'Factory Act 1948 - Section 41 Guidelines', type: 'Compliance', date: '2023-08-05', entity_count: 156 },
];

export default function V2DocumentsPage() {
  const [activeTab, setActiveTab] = useState('All');
  const [isUploading, setIsUploading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState('');
  const tabs = ['All', 'Maintenance', 'SOP', 'Inspection', 'Incident', 'Compliance'];

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setIsUploading(true);
    setUploadStatus('Extracting entities with Gemini & populating Knowledge Graph...');

    const formData = new FormData();
    formData.append('file', file);
    formData.append('doc_type', 'MAINTENANCE_RECORD');
    formData.append('title', file.name);

    try {
      const res = await fetch('http://localhost:8000/api/documents/upload', {
        method: 'POST',
        body: formData,
      });

      if (res.ok) {
        setUploadStatus(`Success! "${file.name}" ingested into Vector Store & Knowledge Graph.`);
      } else {
        setUploadStatus('Upload failed. Check backend logs.');
      }
    } catch (err) {
      console.error(err);
      setUploadStatus('Upload failed. Please ensure backend is running.');
    } finally {
      setIsUploading(false);
    }
  };

  const filteredDocs = activeTab === 'All' 
    ? mockDocs 
    : mockDocs.filter(d => d.type.toLowerCase() === activeTab.toLowerCase());

  return (
    <div className={`${styles.container} fade-in`}>
      <header className={styles.header}>
        <h1 className={styles.title}>Document <span className="gradient-text">Library</span></h1>
        <button className="btn-primary">Connect Data Source</button>
      </header>

      <div className={`glass-card ${styles.statsBar}`}>
        <div className={styles.statItem}>
          <span className={styles.statLabel}>Total Documents</span>
          <span className={styles.statValue} style={{ color: 'var(--accent-cyan)' }}>1,248</span>
        </div>
        <div style={{ width: '1px', background: 'rgba(255,255,255,0.1)', margin: '0 1rem' }}></div>
        <div className={styles.statItem}>
          <span className={styles.statLabel}>Entities Extracted</span>
          <span className={styles.statValue} style={{ color: 'var(--accent-purple)' }}>14,203</span>
        </div>
        <div style={{ width: '1px', background: 'rgba(255,255,255,0.1)', margin: '0 1rem' }}></div>
        <div className={styles.statItem}>
          <span className={styles.statLabel}>Last Ingestion</span>
          <span className={styles.statValue}>2 hrs ago</span>
        </div>
      </div>

      <div className={styles.uploadZone}>
        <span className={styles.uploadIcon}>
          {isUploading ? <UploadCloud size={48} className="animate-bounce" color="var(--accent-purple)" /> : <UploadCloud size={48} color="var(--accent-cyan)" />}
        </span>
        <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>{isUploading ? 'Processing Document...' : 'Drag & Drop Documents'}</h3>
        <p style={{ color: 'var(--text-secondary)', marginBottom: '1.5rem' }}>
          {uploadStatus || 'Support for PDF, DOCX, TXT, CSV (Max 50MB)'}
        </p>
        <label className="btn-secondary" style={{ cursor: 'pointer', display: 'inline-block' }}>
          {isUploading ? 'Uploading...' : 'Browse Files'}
          <input 
            type="file" 
            accept=".pdf,.txt,.docx" 
            style={{ display: 'none' }} 
            onChange={handleFileUpload}
            disabled={isUploading}
          />
        </label>
      </div>

      <div className={styles.filterBar}>
        {tabs.map(tab => (
          <button 
            key={tab} 
            className={`${styles.filterTab} ${activeTab === tab ? styles.active : ''}`}
            onClick={() => setActiveTab(tab)}
          >
            {tab}
          </button>
        ))}
        <div style={{ flex: 1 }}></div>
        <input type="text" placeholder="Search documents..." className="input" style={{ width: '250px', background: 'var(--bg-card)' }} />
      </div>

      <div className={styles.grid}>
        {filteredDocs.map(doc => (
          <DocumentCard key={doc.id} document={doc} />
        ))}
      </div>
    </div>
  );
}
