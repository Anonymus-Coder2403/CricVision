# frontend/

Ayush's domain. React app built via Google Stitch + AntiGravity.

## Stack
- React + Vite
- Tailwind CSS + shadcn/ui
- Axios for API calls to FastAPI (http://localhost:8000)
- Recharts or Plotly.js for charts

## 5 Screens
1. Upload Screen — drag-drop video/image, file type badges, analyze button
2. Analysis Results — per-delivery cards with shot type, confidence badges
3. Statistics Dashboard — key metrics row (runs, RR, boundaries, dot %)
4. Wagon Wheel — polar chart, scoring zones
5. Pitch Map — delivery length distribution

## API Integration
```javascript
// All API calls go to Yash's FastAPI backend
const API_BASE = "http://localhost:8000";

// Upload and analyze
const analyzeVideo = async (file) => {
  const formData = new FormData();
  formData.append("file", file);
  const res = await axios.post(`${API_BASE}/api/analyze`, formData);
  return res.data; // { deliveries, stats, report }
};

// Demo mode (no API key needed)
const getDemoData = async () => {
  const res = await axios.get(`${API_BASE}/api/demo`);
  return res.data;
};
```

## Design System
- Primary: #D85A30 (coral)
- Secondary: #1D9E75 (teal)
- Accent: #378ADD (blue)
- Dark mode first
- Border radius: 12px cards, 8px buttons
- Font: Inter or system sans-serif

## Build Tools
- Generated via Stitch (design → code)
- Coded/refined in AntiGravity IDE
- Fallback: v0 or manual shadcn/ui components
