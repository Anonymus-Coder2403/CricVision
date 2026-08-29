---
name: analyze
argument-hint: [video-or-image-path]
description: Run the full CricVision pipeline on a single delivery clip or image.
---

Analyze the cricket delivery at $ARGUMENTS:

1. Read `agents/preprocessor.py` — call `extract_key_frames("$ARGUMENTS")` or `process_image("$ARGUMENTS")`
2. Read `agents/analyzer.py` — call `analyze_delivery(frames, api_key)` with key from `.env`
3. Print the structured JSON output
4. If analysis succeeded, show: shot_type, delivery length, line, runs, confidence
5. If it failed, show the error and raw Gemini response for debugging

Keep it concise — this is for quick iteration during development.
