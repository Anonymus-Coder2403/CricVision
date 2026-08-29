import React, { useState } from 'react';
import { Activity, BarChart2, Target, Map } from 'lucide-react';
import AnalysisResults from './AnalysisResults';
import StatsDashboard from './StatsDashboard';
import WagonWheel from './WagonWheel';
import PitchMap from './PitchMap';

export default function Dashboard({ results, onReset }) {
  const [activeTab, setActiveTab] = useState('stats');

  if (!results) return null;

  const tabs = [
    { id: 'stats', label: 'Dashboard', icon: <BarChart2 size={18} /> },
    { id: 'analysis', label: 'Deliveries', icon: <Activity size={18} /> },
    { id: 'wagon', label: 'Wagon Wheel', icon: <Target size={18} /> },
    { id: 'pitch', label: 'Pitch Map', icon: <Map size={18} /> }
  ];

  return (
    <div className="animate-fade-in" style={{ padding: '24px 0' }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '32px' }}>
        <div>
          <h1 className="text-gradient">Analysis Complete</h1>
          <p style={{ color: 'var(--text-muted)' }}>Analyzed {results.deliveries?.length || 0} deliveries</p>
        </div>
        <button className="btn btn-secondary" onClick={onReset}>
          Analyze New Video
        </button>
      </div>

      {/* Navigation */}
      <div className="glass-panel" style={{ display: 'flex', gap: '8px', padding: '8px', marginBottom: '32px', overflowX: 'auto' }}>
        {tabs.map(tab => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
              padding: '10px 20px',
              background: activeTab === tab.id ? 'var(--primary)' : 'transparent',
              color: activeTab === tab.id ? 'white' : 'var(--text-muted)',
              border: 'none',
              borderRadius: 'var(--radius-md)',
              cursor: 'pointer',
              fontWeight: 500,
              transition: 'all var(--transition-fast)'
            }}
          >
            {tab.icon}
            {tab.label}
          </button>
        ))}
      </div>

      {/* Content Area */}
      <div style={{ minHeight: '500px' }}>
        {activeTab === 'stats' && <StatsDashboard stats={results.stats} report={results.report} />}
        {activeTab === 'analysis' && <AnalysisResults deliveries={results.deliveries} />}
        {activeTab === 'wagon' && <WagonWheel scoringZones={results.stats?.scoring_zones} />}
        {activeTab === 'pitch' && <PitchMap 
          deliveryBreakdown={results.stats?.delivery_breakdown} 
          lineBreakdown={results.stats?.line_breakdown} 
        />}
      </div>
    </div>
  );
}
