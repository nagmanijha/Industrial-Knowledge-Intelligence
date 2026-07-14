'use client';

import { useEffect, useState } from 'react';
import MetricCard from '@/components/ui/MetricCard';
import styles from './dashboard.module.css';
import { AreaChart, Area, XAxis, YAxis, Tooltip as RechartsTooltip, ResponsiveContainer, PieChart, Pie, Cell, BarChart, Bar, LineChart, Line, Legend } from 'recharts';
import { FileText, Link, CheckCircle, Wrench, AlertTriangle, File, Search, Info } from 'lucide-react';

interface DashboardData {
  metrics: {
    total_documents: number;
    total_entities: number;
    total_relationships: number;
    compliance_score: number;
    avg_equipment_health: number;
    active_alerts: number;
  };
  entity_distribution: { name: string; value: number; color: string }[];
  equipment_scores: { name: string; score: number; status: string }[];
  compliance_trend: { month: string; score: number }[];
  ingestion_timeline: { month: string; documents: number }[];
  recent_activity: { action: string; target: string; time: string; type: string }[];
  quick_stats: Record<string, string | number>;
}

const fallbackData: DashboardData = {
  metrics: { total_documents: 15, total_entities: 45, total_relationships: 62, compliance_score: 81, avg_equipment_health: 71, active_alerts: 7 },
  entity_distribution: [
    { name: 'Equipment', value: 8, color: '#00d4ff' }, { name: 'Personnel', value: 6, color: '#10b981' },
    { name: 'Regulations', value: 7, color: '#f59e0b' }, { name: 'Parameters', value: 5, color: '#7c3aed' },
    { name: 'Failure Modes', value: 4, color: '#ef4444' }, { name: 'Locations', value: 4, color: '#06b6d4' },
    { name: 'Chemicals', value: 3, color: '#f97316' },
  ],
  equipment_scores: [
    { name: 'P-101', score: 62, status: 'Warning' }, { name: 'P-102', score: 85, status: 'Operational' },
    { name: 'C-201', score: 71, status: 'Warning' }, { name: 'HE-301', score: 38, status: 'Critical' },
    { name: 'V-401', score: 91, status: 'Operational' }, { name: 'XV-501', score: 55, status: 'Warning' },
    { name: 'TK-601', score: 78, status: 'Operational' }, { name: 'FN-701', score: 82, status: 'Operational' },
  ],
  compliance_trend: [
    { month: 'Jan', score: 70 }, { month: 'Feb', score: 72 }, { month: 'Mar', score: 74 },
    { month: 'Apr', score: 76 }, { month: 'May', score: 78 }, { month: 'Jun', score: 79 }, { month: 'Jul', score: 81 },
  ],
  ingestion_timeline: [
    { month: 'Jan', documents: 3 }, { month: 'Feb', documents: 2 }, { month: 'Mar', documents: 4 },
    { month: 'Apr', documents: 3 }, { month: 'May', documents: 1 }, { month: 'Jun', documents: 2 }, { month: 'Jul', documents: 5 },
  ],
  recent_activity: [
    { action: 'Document Ingested', target: 'Near-Miss Report: H₂ Leak at HGU', time: '2 hours ago', type: 'document' },
    { action: 'Compliance Alert', target: 'OISD-116 Foam System Test Overdue', time: '5 hours ago', type: 'alert' },
    { action: 'RCA Generated', target: 'P-101 Bearing Failure Analysis', time: '1 day ago', type: 'rca' },
    { action: 'Inspection Completed', target: 'HE-301 Annual Inspection', time: '2 days ago', type: 'inspection' },
    { action: 'Maintenance Scheduled', target: 'XV-501 Actuator Overhaul', time: '3 days ago', type: 'maintenance' },
  ],
  quick_stats: { unplanned_downtime_ytd: '38 hrs', maintenance_cost_ytd: '₹142.5 L', production_loss_ytd: '₹73.5 L', pending_recommendations: 6 },
};

const activityIcons: Record<string, any> = {
  document: FileText, alert: AlertTriangle, rca: Search, inspection: Info, maintenance: Wrench, graph: Link,
};

const getBarColor = (score: number) => {
  if (score >= 80) return '#10b981';
  if (score >= 60) return '#f59e0b';
  return '#ef4444';
};

export default function DashboardPage() {
  const [date, setDate] = useState('');
  const [data, setData] = useState<DashboardData>(fallbackData);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setDate(new Intl.DateTimeFormat('en-US', { dateStyle: 'full', timeStyle: 'short' }).format(new Date()));
    const timer = setInterval(() => {
      setDate(new Intl.DateTimeFormat('en-US', { dateStyle: 'full', timeStyle: 'short' }).format(new Date()));
    }, 60000);

    fetch('/api/dashboard/overview')
      .then(res => res.json())
      .then(d => { setData(d); setLoading(false); })
      .catch(() => setLoading(false));

    return () => clearInterval(timer);
  }, []);

  const m = data.metrics;

  return (
    <div className={`${styles.container} fade-in`}>
      <header className={styles.header}>
        <div>
          <h1 className={styles.headerTitle}>Operations <span className="gradient-text">Dashboard</span></h1>
          <p className={styles.headerSubtitle}>{date}</p>
        </div>
        <div className={styles.quickStats}>
          {Object.entries(data.quick_stats || {}).slice(0, 3).map(([key, val]) => (
            <div key={key} className={styles.quickStat}>
              <span className={styles.quickStatValue}>{String(val)}</span>
              <span className={styles.quickStatLabel}>{key.replace(/_/g, ' ').replace('ytd', 'YTD')}</span>
            </div>
          ))}
        </div>
      </header>

      <div className={styles.gridCards}>
        <MetricCard title="Total Documents" value={String(m.total_documents)} icon={<FileText size={20} />} trend="up" trendValue="+5" color="var(--accent-cyan)" />
        <MetricCard title="Knowledge Entities" value={String(m.total_entities)} icon={<Link size={20} />} trend="up" trendValue="+12" color="var(--accent-purple)" />
        <MetricCard title="Compliance Score" value={`${m.compliance_score}%`} icon={<CheckCircle size={20} />} trend="up" trendValue="+3%" color="var(--accent-green)" />
        <MetricCard title="Avg Equipment Health" value={`${m.avg_equipment_health}%`} icon={<Wrench size={20} />} trend="down" trendValue="-2%" color="var(--accent-orange)" />
        <MetricCard title="Active Alerts" value={String(m.active_alerts)} icon={<AlertTriangle size={20} />} trend="up" trendValue="+2" color="var(--accent-red)" />
      </div>

      <div className={styles.gridCharts}>
        <div className={`glass-card ${styles.chartCard}`}>
          <h2 className={styles.chartTitle}>📈 Document Ingestion Timeline</h2>
          <div className={styles.chartContainer}>
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data.ingestion_timeline}>
                <defs>
                  <linearGradient id="colorDocs" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#00d4ff" stopOpacity={0.8}/>
                    <stop offset="95%" stopColor="#00d4ff" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <XAxis dataKey="month" stroke="#6b7280" fontSize={12} />
                <YAxis stroke="#6b7280" fontSize={12} />
                <RechartsTooltip contentStyle={{ backgroundColor: '#1f2937', border: '1px solid #00d4ff', borderRadius: '8px', color: '#f9fafb' }} />
                <Area type="monotone" dataKey="documents" stroke="#00d4ff" strokeWidth={2} fillOpacity={1} fill="url(#colorDocs)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className={`glass-card ${styles.chartCard}`}>
          <h2 className={styles.chartTitle}>🧩 Entity Distribution</h2>
          <div className={styles.chartContainer}>
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={data.entity_distribution} cx="50%" cy="50%" innerRadius={55} outerRadius={80} paddingAngle={3} dataKey="value">
                  {data.entity_distribution.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <RechartsTooltip contentStyle={{ backgroundColor: '#1f2937', border: '1px solid #7c3aed', borderRadius: '8px', color: '#f9fafb' }} />
                <Legend verticalAlign="bottom" height={36} wrapperStyle={{ fontSize: '12px' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className={`glass-card ${styles.chartCard}`}>
          <h2 className={styles.chartTitle}>🏥 Equipment Health Scores</h2>
          <div className={styles.chartContainer}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data.equipment_scores} layout="vertical" margin={{ left: 10 }}>
                <XAxis type="number" domain={[0, 100]} stroke="#6b7280" fontSize={12} />
                <YAxis type="category" dataKey="name" stroke="#6b7280" fontSize={11} width={55} />
                <RechartsTooltip contentStyle={{ backgroundColor: '#1f2937', border: '1px solid #f59e0b', borderRadius: '8px', color: '#f9fafb' }} />
                <Bar dataKey="score" radius={[0, 4, 4, 0]} barSize={16}>
                  {data.equipment_scores.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={getBarColor(entry.score)} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className={`glass-card ${styles.chartCard}`}>
          <h2 className={styles.chartTitle}>📊 Compliance Trend</h2>
          <div className={styles.chartContainer}>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={data.compliance_trend}>
                <XAxis dataKey="month" stroke="#6b7280" fontSize={12} />
                <YAxis stroke="#6b7280" domain={[60, 100]} fontSize={12} />
                <RechartsTooltip contentStyle={{ backgroundColor: '#1f2937', border: '1px solid #10b981', borderRadius: '8px', color: '#f9fafb' }} />
                <Line type="monotone" dataKey="score" stroke="#10b981" strokeWidth={3} dot={{ r: 5, fill: '#10b981', stroke: '#0a0e1a', strokeWidth: 2 }} activeDot={{ r: 7 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className={styles.bottomSection}>
        <div className={`glass-card ${styles.activityFeed}`}>
          <h2 className={styles.chartTitle}>🕐 Recent Activity</h2>
          <div className={styles.activityList}>
            {data.recent_activity.map((item, i) => (
              <div key={i} className={`${styles.activityItem} slide-up`} style={{ animationDelay: `${i * 0.1}s` }}>
                <span className={styles.activityIcon}>
                  {item.type && activityIcons[item.type] ? 
                    (() => { const Icon = activityIcons[item.type]; return <Icon size={18} />; })() 
                    : <Info size={18} />}
                </span>
                <div className={styles.activityContent}>
                  <span className={styles.activityAction}>{item.action}</span>
                  <span className={styles.activityTarget}>{item.target}</span>
                </div>
                <span className={styles.activityTime}>{item.time}</span>
              </div>
            ))}
          </div>
        </div>

        <div className={`glass-card ${styles.quickActions}`}>
          <h2 className={styles.chartTitle}>⚡ Quick Actions</h2>
          <div className={styles.actionsList}>
            <a href="/copilot" className={styles.actionButton}>
              <Search size={18} /> Ask Copilot
            </a>
            <a href="/documents" className={styles.actionButton}>
              <File size={18} /> Upload Document
            </a>
            <a href="/compliance" className={styles.actionButton}>
              <CheckCircle size={18} /> Run Compliance Check
            </a>
            <a href="/maintenance" className={styles.actionButton}>
              <Wrench size={18} /> View Maintenance Plan
            </a>
            <a href="/knowledge-graph" className={styles.actionButton}>
              <Link size={18} /> Explore Knowledge Graph
            </a>
          </div>
        </div>
      </div>
    </div>
  );
}



