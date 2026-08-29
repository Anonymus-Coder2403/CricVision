---
paths:
  - "agents/analyzer.py"
  - "agents/reporter.py"
  - "prompts/**/*.py"
---

# Gemini API Rules

- Always use `google.generativeai` SDK, never raw HTTP
- Model: `gemini-2.5-flash` for analysis, `gemini-2.5-flash` for reports
- Analysis calls: temperature 0.1, response_mime_type "application/json"
- Report calls: temperature 0.7, no JSON mode
- Max 5 images per API call — Gemini charges per image token
- Always wrap in try/except: catch `google.api_core.exceptions` and `json.JSONDecodeError`
- On failure: log error, return a skeleton dict with all fields set to null
- Never retry more than once — we're on free tier rate limits
- API key from `os.getenv("GEMINI_API_KEY")` only
