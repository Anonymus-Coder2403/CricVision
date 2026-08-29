import React from 'react';

export default function StatsDashboard({ stats, report }) {
  if (!stats) return null;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
      
      {/* Key Metrics Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '24px' }}>
        
        <div className="glass-panel" style={{ padding: '24px', textAlign: 'center' }}>
          <div style={{ color: 'var(--text-muted)', marginBottom: '8px', fontSize: '0.9rem', textTransform: 'uppercase' }}>Total Runs</div>
          <div className="text-gradient" style={{ fontSize: '3rem', lineHeight: '1', fontWeight: 'bold' }}>{stats.total_runs}</div>
          <div style={{ color: 'var(--text-muted)', marginTop: '8px', fontSize: '0.8rem' }}>Off {stats.total_balls} balls</div>
        </div>

        <div className="glass-panel" style={{ padding: '24px', textAlign: 'center' }}>
          <div style={{ color: 'var(--text-muted)', marginBottom: '8px', fontSize: '0.9rem', textTransform: 'uppercase' }}>Run Rate</div>
          <div className="text-gradient" style={{ fontSize: '3rem', lineHeight: '1', fontWeight: 'bold' }}>{stats.run_rate?.toFixed(1)}</div>
        </div>

        <div className="glass-panel" style={{ padding: '24px', textAlign: 'center' }}>
          <div style={{ color: 'var(--text-muted)', marginBottom: '8px', fontSize: '0.9rem', textTransform: 'uppercase' }}>Boundaries</div>
          <div style={{ fontSize: '2.5rem', lineHeight: '1.2', fontWeight: 'bold' }}>
            <span style={{ color: 'var(--primary)' }}>{stats.boundaries?.fours}</span>
            <span style={{ fontSize: '1rem', color: 'var(--text-muted)', margin: '0 4px' }}>x4</span> 
            <span style={{ color: 'var(--accent)' }}>{stats.boundaries?.sixes}</span>
            <span style={{ fontSize: '1rem', color: 'var(--text-muted)', margin: '0 4px' }}>x6</span>
          </div>
        </div>

        <div className="glass-panel" style={{ padding: '24px', textAlign: 'center' }}>
          <div style={{ color: 'var(--text-muted)', marginBottom: '8px', fontSize: '0.9rem', textTransform: 'uppercase' }}>Dot Balls</div>
          <div style={{ fontSize: '3rem', lineHeight: '1', fontWeight: 'bold' }}>{stats.dot_balls}</div>
          <div style={{ color: 'var(--text-muted)', marginTop: '8px', fontSize: '0.8rem' }}>{stats.dot_ball_percentage?.toFixed(1)}%</div>
        </div>
      </div>

      {/* AI Report */}
      <div className="glass-panel" style={{ padding: '32px' }}>
        <h3 style={{ marginBottom: '16px', display: 'flex', alignItems: 'center', gap: '8px' }}>
          <span style={{ color: 'var(--primary)' }}>✦</span> AI Match Report
        </h3>
        <div style={{ lineHeight: '1.8', color: 'var(--text-main)', fontSize: '1.05rem', whiteSpace: 'pre-wrap' }}>
          {report}
        </div>
      </div>

    </div>
  );
}
