import React from 'react';
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Tooltip } from 'recharts';

export default function WagonWheel({ scoringZones }) {
  if (!scoringZones) return <p style={{ color: 'var(--text-muted)' }}>No data available for Wagon Wheel.</p>;

  // Format data for Recharts RadarChart
  const data = Object.keys(scoringZones).map(zone => ({
    subject: zone.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase()),
    runs: scoringZones[zone],
    fullMark: Math.max(...Object.values(scoringZones)) + 2
  }));

  return (
    <div className="glass-panel" style={{ padding: '32px', height: '500px', display: 'flex', flexDirection: 'column' }}>
      <h3 style={{ marginBottom: '24px', textAlign: 'center' }}>Scoring Zones</h3>
      
      <div style={{ flex: 1, minHeight: 0 }}>
        <ResponsiveContainer width="100%" height="100%">
          <RadarChart cx="50%" cy="50%" outerRadius="70%" data={data}>
            <PolarGrid stroke="var(--border-subtle)" />
            <PolarAngleAxis dataKey="subject" tick={{ fill: 'var(--text-muted)', fontSize: 14 }} />
            <PolarRadiusAxis angle={90} domain={[0, 'auto']} tick={{ fill: 'var(--text-muted)' }} />
            <Tooltip 
              contentStyle={{ backgroundColor: 'var(--bg-panel)', border: 'var(--glass-border)', borderRadius: 'var(--radius-md)' }}
              itemStyle={{ color: 'var(--primary)' }}
            />
            <Radar name="Runs" dataKey="runs" stroke="var(--primary)" fill="var(--primary)" fillOpacity={0.5} />
          </RadarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
