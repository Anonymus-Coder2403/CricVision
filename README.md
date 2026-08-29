# CricVision — AI Cricket Analyst

> Hawk-Eye for the masses. No cameras. No radar. Just a phone and an API key.

CricVision analyzes cricket match video clips and images using Google's Gemini multimodal AI to extract delivery-level statistics and generates visual dashboards with AI-powered match reports.

**Built for:** Build With AI :: Agentic Premier League (3 May 2026)
**Team:** Ayush (Frontend) + Yash (AI Backend)

## Architecture

```
React Frontend (Ayush)  →  FastAPI Backend (Yash)  →  4 Agent Pipeline  →  Gemini 3 Flash
  (Stitch + AntiGravity)     (api/main.py)              (agents/*.py)       (multimodal AI)
```

## Quick Start

```bash
# Install
git clone https://github.com/your-username/cricvision.git
cd cricvision
pip install -r requirements.txt
cp .env.example .env  # Add your Gemini API key

# Run backend (Yash)
uvicorn api.main:app --reload --port 8000

# Run frontend (Ayush)
cd frontend/react-app && npm install && npm run dev

# Or run Streamlit fallback
streamlit run app.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/analyze` | Upload video/image, run full pipeline |
| POST | `/api/analyze/batch` | Upload multiple clips, aggregate stats |
| POST | `/api/analyze/image` | Quick single-image analysis |
| GET | `/api/demo` | Pre-cached demo results (no API key) |
| GET | `/api/health` | Health check |

## Project Structure

```
cricvision/
├── CLAUDE.md                         # Project brain for Claude Code
├── .claude/                          # Claude Code configuration
│   ├── agents/                       #   Agent definitions
│   ├── commands/                     #   Slash commands (/analyze, /demo, /batch-analyze)
│   ├── hooks/                        #   Pre-commit + lint hooks
│   ├── rules/                        #   Context-aware coding rules
│   ├── skills/                       #   Gemini analysis + visualization skills
│   └── settings.json                 #   Permissions and config
├── api/                              # FastAPI server (Yash)
│   └── main.py                       #   Routes connecting React → agents
├── agents/                           # 4-agent pipeline (Yash)
│   ├── preprocessor.py               #   Frame extraction (OpenCV)
│   ├── analyzer.py                   #   Gemini multimodal analysis
│   ├── statistician.py               #   Statistics aggregation
│   └── reporter.py                   #   Match report generation
├── prompts/                          # Gemini prompt templates
│   └── delivery_prompt.py            #   Core analysis prompt
├── utils/                            # Helpers
│   ├── schemas.py                    #   Data schemas and validation
│   └── visualizations.py             #   Plotly chart generators
├── frontend/                         # React app (Ayush)
│   └── react-app/                    #   Stitch-generated screens
│       └── src/
│           ├── App.jsx               #   Main app (replace with Stitch output)
│           └── api.js                #   API service layer
├── sample_data/                      # Demo data for fallback
├── app.py                            # Streamlit fallback (standalone)
└── requirements.txt
```

## Frontend Screens (Ayush)

1. **Upload** — Drag-drop video/image, file preview, analyze button
2. **Analysis Results** — Per-delivery cards with shot type, confidence
3. **Statistics Dashboard** — Key metrics (runs, RR, boundaries, dot %)
4. **Wagon Wheel** — Polar chart showing scoring zones
5. **Pitch Map** — Delivery length distribution

## Tech Stack

| Layer | Tech | Who |
|-------|------|-----|
| Frontend | React + Vite + Tailwind + shadcn/ui | Ayush |
| Design | Google Stitch | Ayush |
| IDE | Google AntiGravity | Both |
| API | FastAPI + Uvicorn | Yash |
| AI | Gemini 3 Flash (multimodal) | Yash |
| Video | OpenCV | Yash |
| Charts | Plotly / Recharts | Both |
| Fallback | Streamlit | Yash |

## Tags

GDG Cloud New Delhi | GDG New Delhi | #BWAI-APL-DELHI
