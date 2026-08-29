# CricVision — AI Cricket Analyst

## What This Is
Hackathon project for Build With AI :: Agentic Premier League (3 May 2026, GDG Delhi).
Accepts cricket match video clips or images, uses Gemini multimodal API to extract
delivery-level details (shot type, delivery type, line, length, direction, outcome),
aggregates statistics, and generates match reports with visualizations.

## Team
- **Ayush** — Frontend (React via Stitch + AntiGravity, UI/UX)
- **Yash** — AI Backend (Gemini integration, agents, FastAPI)

## Architecture
```
React Frontend (Ayush)  →  FastAPI Backend (Yash)  →  4 Agent Pipeline  →  Gemini 3 Flash
   (Stitch UI)               (api/main.py)           (agents/*.py)        (multimodal)
```

## Stack
### Backend (Yash)
- Python 3.11+, FastAPI (API server), Uvicorn
- Google Gemini 3 Flash (`google-generativeai` SDK)
- OpenCV (`cv2`) for frame extraction, Pillow for images

### Frontend (Ayush)
- React + Vite (generated via Google Stitch, coded in AntiGravity)
- Tailwind CSS + shadcn/ui for styling
- Plotly.js / Recharts for wagon wheel + pitch map charts
- Axios for API calls to FastAPI

### Fallback
- Streamlit app (`app.py`) — fully working, use if React breaks during demo

## Commands
```bash
# Backend
pip install -r requirements.txt
cd api && uvicorn main:app --reload --port 8000

# Frontend
cd frontend/react-app && npm install && npm run dev

# Fallback
streamlit run app.py

# Tests
python -m pytest tests/
```

## Project Layout
```
api/               → FastAPI server (main.py, routes) — connects React to agents
agents/            → 4 pipeline agents (preprocessor, analyzer, statistician, reporter)
prompts/           → Gemini prompt templates — load-bearing, edit with care
utils/             → Visualization helpers and data schemas
frontend/          → React app (Ayush's domain, built via Stitch + AntiGravity)
sample_data/       → Pre-cached demo results for fallback
app.py             → Streamlit fallback (fully working alternative to React)
```

## 5 Frontend Screens (Ayush)
1. **Upload Screen** — drag-drop video/image, file preview, analyze button
2. **Analysis Results** — per-delivery JSON cards with shot type, confidence badges
3. **Statistics Dashboard** — key metrics (runs, RR, boundaries, dot %), summary cards
4. **Wagon Wheel** — polar chart showing scoring zones
5. **Pitch Map** — delivery length distribution visualization

## Agent Pipeline (Yash)
```
Upload → Preprocessor → Analyzer (Gemini) → Statistician → Reporter (Gemini) → Response
```

## API Endpoints
```
POST /api/analyze          — Upload video/image, run full pipeline, return JSON
POST /api/analyze/image    — Single image analysis
GET  /api/demo             — Return pre-cached demo results (no API key needed)
GET  /api/health           — Health check
```

## Conventions
- All Gemini calls: `response_mime_type: "application/json"`, temperature 0.1
- Report generation: temperature 0.7
- Every agent is a pure function: input → output, no side effects
- Error handling: never crash on bad Gemini response, fallback to null fields
- Frame extraction: 5 frames, evenly spaced across clip
- CORS enabled for localhost:5173 (Vite dev server)

## Critical Rules
- NEVER hardcode API keys — use `.env` / `os.getenv("GEMINI_API_KEY")`
- NEVER call Gemini without try/except
- ALWAYS validate JSON before passing downstream
- Keep prompts in `prompts/` — not inline in agent code
- Pre-cache demo results in `sample_data/` — never rely on live API for demo
- React frontend talks to FastAPI only via `/api/*` routes
- Streamlit app is independent — it calls agents directly, no FastAPI needed

## Integration Notes
- FastAPI runs on port 8000, React dev server on port 5173
- CORS middleware allows `http://localhost:5173` and `http://localhost:3000`
- File uploads via multipart/form-data to `/api/analyze`
- Response is the full pipeline output: deliveries array + stats + report
