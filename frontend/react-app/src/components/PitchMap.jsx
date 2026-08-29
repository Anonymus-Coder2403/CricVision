import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';

export default function PitchMap({ deliveryBreakdown, lineBreakdown }) {
  if (!deliveryBreakdown || !lineBreakdown) return null;

  // Format Length Data
  const lengthData = Object.keys(deliveryBreakdown).map(length => ({
    name: length.charAt(0).toUpperCase() + length.slice(1),
    deliveries: deliveryBreakdown[length]
  }));

  // Format Line Data
  const lineData = Object.keys(lineBreakdown).map(line => ({
    name: line.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase()),
    deliveries: lineBreakdown[line]
  }));

  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '24px' }}>
      
      {/* Length Breakdown */}
      <div className="glass-panel" style={{ padding: '32px', height: '400px' }}>
        <h3 style={{ marginBottom: '24px', textAlign: 'center' }}>Delivery Length</h3>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={lengthData} margin={{ top: 20, right: 30, left: 0, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="var(--border-subtle)" vertical={false} />
            <XAxis dataKey="name" stroke="var(--text-muted)" tick={{ fill: 'var(--text-muted)' }} />
            <YAxis allowDecimals={false} stroke="var(--text-muted)" tick={{ fill: 'var(--text-muted)' }} />
            <Tooltip 
              cursor={{ fill: 'rgba(255, 255, 255, 0.05)' }}
              contentStyle={{ backgroundColor: 'var(--bg-panel)', border: 'var(--glass-border)', borderRadius: 'var(--radius-md)' }} 
            />
            <Bar dataKey="deliveries" fill="var(--accent)" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Line Breakdown */}
      <div className="glass-panel" style={{ padding: '32px', height: '400px' }}>
        <h3 style={{ marginBottom: '24px', textAlign: 'center' }}>Delivery Line</h3>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={lineData} margin={{ top: 20, right: 30, left: 0, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="var(--border-subtle)" vertical={false} />
            <XAxis dataKey="name" stroke="var(--text-muted)" tick={{ fill: 'var(--text-muted)' }} />
            <YAxis allowDecimals={false} stroke="var(--text-muted)" tick={{ fill: 'var(--text-muted)' }} />
            <Tooltip 
              cursor={{ fill: 'rgba(255, 255, 255, 0.05)' }}
              contentStyle={{ backgroundColor: 'var(--bg-panel)', border: 'var(--glass-border)', borderRadius: 'var(--radius-md)' }} 
            />
            <Bar dataKey="deliveries" fill="var(--primary)" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

    </div>
  );
}
