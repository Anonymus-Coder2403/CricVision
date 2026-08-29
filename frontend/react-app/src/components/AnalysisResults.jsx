import React from 'react';

export default function AnalysisResults({ deliveries }) {
  if (!deliveries || deliveries.length === 0) {
    return <p style={{ color: 'var(--text-muted)' }}>No delivery data available.</p>;
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
      {deliveries.map((item, index) => (
        <div key={index} className="glass-panel" style={{ padding: '24px', display: 'flex', flexWrap: 'wrap', gap: '24px' }}>
          
          {/* Header / Outcome */}
          <div style={{ flex: '1 1 200px', display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '8px' }}>
              <span style={{ fontSize: '1.2rem', fontWeight: 600, color: 'var(--text-muted)' }}>
                #{index + 1}
              </span>
              <span className={`badge ${item.outcome.boundary ? 'badge-success' : 'badge-info'}`}>
                {item.outcome.runs} Runs
              </span>
              {item.outcome.wicket && (
                <span className="badge badge-warning">Wicket</span>
              )}
            </div>
            <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>
              {item.context.bowler_name} to {item.context.batsman_name}
            </p>
          </div>

          {/* Delivery Details */}
          <div style={{ flex: '1 1 200px' }}>
            <h4 style={{ color: 'var(--text-muted)', fontSize: '0.8rem', textTransform: 'uppercase', marginBottom: '8px' }}>Delivery</h4>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '8px', fontSize: '0.9rem' }}>
              <div><span style={{ color: 'var(--text-muted)' }}>Type:</span> <span style={{ textTransform: 'capitalize' }}>{item.delivery.delivery_type} ({item.delivery.pace_variant || item.delivery.spin_variant})</span></div>
              <div><span style={{ color: 'var(--text-muted)' }}>Length:</span> <span style={{ textTransform: 'capitalize' }}>{item.delivery.length}</span></div>
              <div><span style={{ color: 'var(--text-muted)' }}>Line:</span> <span style={{ textTransform: 'capitalize' }}>{item.delivery.line?.replace('_', ' ')}</span></div>
              {item.delivery.swing_movement && <div><span style={{ color: 'var(--text-muted)' }}>Swing:</span> <span style={{ textTransform: 'capitalize' }}>{item.delivery.swing_movement}</span></div>}
            </div>
          </div>

          {/* Shot Details */}
          <div style={{ flex: '1 1 200px' }}>
            <h4 style={{ color: 'var(--text-muted)', fontSize: '0.8rem', textTransform: 'uppercase', marginBottom: '8px' }}>Shot</h4>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '8px', fontSize: '0.9rem' }}>
              <div><span style={{ color: 'var(--text-muted)' }}>Type:</span> <span style={{ textTransform: 'capitalize' }}>{item.shot.shot_type?.replace('_', ' ')}</span></div>
              <div><span style={{ color: 'var(--text-muted)' }}>Direction:</span> <span style={{ textTransform: 'capitalize' }}>{item.shot.shot_direction?.replace('_', ' ')}</span></div>
              <div><span style={{ color: 'var(--text-muted)' }}>Elevation:</span> <span style={{ textTransform: 'capitalize' }}>{item.shot.elevation}</span></div>
              <div><span style={{ color: 'var(--text-muted)' }}>Timing:</span> <span style={{ textTransform: 'capitalize' }}>{item.shot.timing?.replace('_', ' ')}</span></div>
            </div>
          </div>
          
        </div>
      ))}
    </div>
  );
}
