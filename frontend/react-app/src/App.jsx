import React, { useState } from "react";
import { analyzeVideo, getDemoData } from "./api";
import UploadScreen from "./components/UploadScreen";
import Dashboard from "./components/Dashboard";

export default function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleAnalyze = async (file) => {
    if (!file) return;
    setLoading(true);
    setError(null);
    try {
      const data = await analyzeVideo(file);
      setResults(data);
    } catch (err) {
      setError(err.response?.data?.detail || err.message || "An error occurred during analysis.");
    } finally {
      setLoading(false);
    }
  };

  const handleDemo = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await getDemoData();
      setResults(data);
    } catch (err) {
      setError(err.response?.data?.detail || err.message || "Failed to load demo data.");
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setResults(null);
    setError(null);
  };

  return (
    <div style={{ maxWidth: '1200px', margin: "0 auto", padding: '24px', width: '100%' }}>
      {/* Top Navigation / Header */}
      {results && (
        <header style={{ display: 'flex', alignItems: 'center', marginBottom: '24px', paddingBottom: '16px', borderBottom: '1px solid var(--border-subtle)' }}>
          <h2 className="text-gradient" style={{ margin: 0 }}>CricVision AI</h2>
        </header>
      )}

      {/* Main Content Area */}
      <main>
        {!results ? (
          <UploadScreen 
            onAnalyze={handleAnalyze} 
            onDemo={handleDemo} 
            loading={loading} 
            error={error} 
          />
        ) : (
          <Dashboard 
            results={results} 
            onReset={handleReset} 
          />
        )}
      </main>

      {/* Footer */}
      <footer style={{ marginTop: '64px', textAlign: 'center', color: "var(--text-muted)", fontSize: '0.85rem', padding: '24px 0', borderTop: '1px solid var(--border-subtle)' }}>
        Built for Build With AI :: Agentic Premier League | GDG Delhi
      </footer>
    </div>
  );
}
