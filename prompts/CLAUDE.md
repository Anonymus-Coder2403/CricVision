# prompts/

Gemini prompt templates. These are the single most critical asset in the project.

- `delivery_prompt.py` — System prompt + analysis prompt for per-delivery extraction
- Changes here directly affect JSON output quality and downstream parsing
- Always test prompt changes against at least 3 sample clips before committing
- Keep temperature at 0.1 for analysis prompts — consistency over creativity
- The JSON schema in ANALYSIS_PROMPT must match `utils/schemas.py` exactly
