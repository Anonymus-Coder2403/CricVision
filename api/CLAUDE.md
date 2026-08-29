# api/

FastAPI server connecting Ayush's React frontend to Yash's agent pipeline.

- `main.py` — All routes. CORS enabled for localhost:5173 (Vite) and :3000 (CRA).
- Endpoints: POST /api/analyze, POST /api/analyze/batch, POST /api/analyze/image, GET /api/demo, GET /api/health
- File uploads via multipart/form-data
- Calls agents directly — preprocessor → analyzer → statistician → reporter
- Run with: `uvicorn api.main:app --reload --port 8000`
