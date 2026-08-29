# agents/

Four pipeline agents. Each is a single Python file with pure functions.
Order: preprocessor → analyzer → statistician → reporter.

- `preprocessor.py` — OpenCV frame extraction + scorecard cropping. No AI calls.
- `analyzer.py` — Gemini multimodal API. The core of the project. Prompt lives in `prompts/`.
- `statistician.py` — Pure Python aggregation. No external dependencies beyond stdlib.
- `reporter.py` — Gemini text generation for match reports. Creative temperature (0.7).

Every function signature: `def agent_name(input_data, ...) -> output_data`
No global state. No side effects. No file I/O except temp files in preprocessor.
