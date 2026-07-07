'use client';

interface MetricCardProps {
  title: string;
  value: string | number;
  icon: string;
  trend?: 'up' | 'down' | 'neutral';
  trendValue?: string;
  color?: string;
}

export default function MetricCard({ title, value, icon, trend, trendValue, color = 'var(--accent-cyan)' }: MetricCardProps) {
  const getTrendColor = () => {
    if (trend === 'up') return 'var(--accent-green)';
    if (trend === 'down') return 'var(--accent-red)';
    return 'var(--text-secondary)';
  };

  const getTrendIcon = () => {
    if (trend === 'up') return '↑';
    if (trend === 'down') return '↓';
    return '→';
  };

  return (
    <div className="glass-card metric-card" style={{ display: 'flex', flexDirection: 'column', gap: '1rem', padding: '1.5rem' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <h3 style={{ margin: 0, fontSize: '0.875rem', color: 'var(--text-secondary)', fontWeight: 500 }}>{title}</h3>
        <span style={{ fontSize: '1.5rem', opacity: 0.8 }}>{icon}</span>
      </div>
      <div style={{ display: 'flex', alignItems: 'baseline', gap: '1rem' }}>
        <div style={{ fontSize: '2rem', fontWeight: 700, color, textShadow: `0 0 10px ${color}40` }}>
          {value}
        </div>
        {trend && (
          <div style={{ fontSize: '0.875rem', color: getTrendColor(), display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
            <span>{getTrendIcon()}</span>
            <span>{trendValue}</span>
          </div>
        )}
      </div>
    </div>
  );
}
