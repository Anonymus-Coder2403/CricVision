import React, { useState } from 'react';
import { UploadCloud, Play, AlertCircle } from 'lucide-react';

export default function UploadScreen({ onAnalyze, onDemo, loading, error }) {
  const [isDragging, setIsDragging] = useState(false);
  const [file, setFile] = useState(null);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setIsDragging(true);
    } else if (e.type === 'dragleave') {
      setIsDragging(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e) => {
    e.preventDefault();
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  return (
    <div className="animate-fade-in" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', minHeight: '80vh' }}>
      <div style={{ textAlign: 'center', marginBottom: '40px' }}>
        <h1 className="text-gradient" style={{ fontSize: '3rem', marginBottom: '16px' }}>CricVision AI</h1>
        <p style={{ color: 'var(--text-muted)', fontSize: '1.2rem', maxWidth: '600px' }}>
          Upload a cricket delivery clip or image to get professional-grade biomechanical and match analysis in seconds.
        </p>
      </div>

      <div 
        className="glass-panel"
        style={{ 
          width: '100%', 
          maxWidth: '600px', 
          padding: '40px',
          textAlign: 'center',
          border: isDragging ? '2px dashed var(--primary)' : '2px dashed var(--border-subtle)',
          backgroundColor: isDragging ? 'rgba(59, 130, 246, 0.05)' : 'var(--bg-card)',
          transition: 'all var(--transition-normal)'
        }}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        <div style={{ marginBottom: '24px' }}>
          <UploadCloud 
            size={64} 
            color={isDragging ? 'var(--primary)' : 'var(--text-muted)'} 
            style={{ 
              transition: 'all var(--transition-normal)',
              transform: isDragging ? 'scale(1.1)' : 'scale(1)'
            }} 
          />
        </div>
        
        <h3 style={{ marginBottom: '8px' }}>
          {file ? file.name : "Drag & drop your video or image"}
        </h3>
        <p style={{ color: 'var(--text-muted)', marginBottom: '24px', fontSize: '0.9rem' }}>
          Supports MP4, MOV, JPG, PNG (Max 50MB)
        </p>

        <input 
          type="file" 
          id="file-upload" 
          style={{ display: 'none' }} 
          accept="video/*,image/*" 
          onChange={handleChange} 
        />
        
        <div style={{ display: 'flex', gap: '16px', justifyContent: 'center' }}>
          <label htmlFor="file-upload" className="btn btn-secondary">
            Browse Files
          </label>
          <button 
            className="btn btn-primary" 
            onClick={() => onAnalyze(file)} 
            disabled={!file || loading}
          >
            {loading ? "Analyzing..." : "Analyze"}
          </button>
        </div>
      </div>

      {error && (
        <div className="glass-panel animate-fade-in" style={{ marginTop: '24px', padding: '16px', display: 'flex', alignItems: 'center', gap: '12px', borderLeft: '4px solid #ef4444' }}>
          <AlertCircle color="#ef4444" />
          <p style={{ color: '#fca5a5' }}>{error}</p>
        </div>
      )}

      <div style={{ marginTop: '48px', textAlign: 'center' }}>
        <p style={{ color: 'var(--text-muted)', marginBottom: '16px' }}>Don't have a video handy?</p>
        <button className="btn btn-secondary" onClick={onDemo} disabled={loading}>
          <Play size={16} /> Try Demo Mode
        </button>
      </div>
    </div>
  );
}
