---
name: gemini-analysis
description: Best practices for cricket video analysis using Gemini multimodal API. Auto-applies when working on analysis prompts or Gemini integration.
user-invocable: true
---

# Gemini Cricket Analysis Skill

## Prompt Engineering
- Send frames as PIL Image objects, not base64 — the SDK handles conversion
- Include frame index labels: "Frame 1 of 5", "Frame 2 of 5" etc.
- Put the analysis prompt AFTER all images — Gemini processes images first
- Use explicit JSON schema in the prompt — don't assume Gemini knows the structure
- Include cricket-specific guidance: "Look at foot position for shot type",
  "Check bat angle for drive vs cut", "Use pitch markings for line/length"

## Common Failure Modes
- Gemini returns free text instead of JSON → check response_mime_type is set
- Shot type hallucination on ambiguous frames → add confidence scoring
- Replay frames analyzed as live → instruct Gemini to check for scorecard presence
- Wrong batsman handedness → look at grip hand position, not stance alone
- Delivery type confusion (medium pace vs spin) → focus on bowler arm action at release

## Performance
- 5 frames is optimal: more = slower + more tokens, fewer = less context
- Gemini Flash: ~2-4 seconds per call with 5 images
- Free tier: ~15 requests/minute — plan for batching delays
- Cache results aggressively — same clip should never be analyzed twice

## Structured Output Schema
Always enforce this via response_mime_type and explicit schema in prompt.
See `prompts/delivery_prompt.py` for the canonical schema.
