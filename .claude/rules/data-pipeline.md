---
paths:
  - "agents/*.py"
  - "utils/schemas.py"
---

# Data Pipeline Rules

- Every agent function is pure: takes input, returns output, no globals
- Use Pydantic models from `utils/schemas.py` for type safety
- Null handling: every field in DeliveryAnalysis can be None
- Pipeline order is strict: preprocessor → analyzer → statistician → reporter
- Never skip the statistician — even for single delivery, wrap in a list
- All intermediate results should be JSON-serializable for caching
- Save intermediate results to `sample_data/` for demo mode fallback
