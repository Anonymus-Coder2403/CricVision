---
paths:
  - "api/**/*.py"
---

# FastAPI Rules

- CORS: allow localhost:5173 (Vite) and localhost:3000 (CRA)
- All routes under `/api/` prefix
- File uploads: use `UploadFile = File(...)` with multipart/form-data
- Always validate file extensions before processing
- Save uploads to tempfile, clean up in finally block
- Return structured JSON: `{ deliveries, stats, report }`
- Error responses: use HTTPException with clear detail messages
- Health endpoint must report: status, gemini_configured, demo_available
- Never return raw Gemini responses — always validate/sanitize first
- Run with: `uvicorn api.main:app --reload --port 8000`
