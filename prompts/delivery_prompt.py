"""Gemini prompt templates for cricket delivery analysis.

WARNING: These prompts are load-bearing. Small changes can break JSON parsing
downstream. Test any edits against sample_data/ before committing.
"""

SYSTEM_PROMPT = """You are an expert cricket analyst with deep knowledge of batting \
shots, bowling techniques, and match statistics. You analyze frames from cricket \
match deliveries with precision.

You always respond with valid JSON only. No markdown. No explanation. No preamble."""


ANALYSIS_PROMPT = """Analyze these cricket delivery frames and return a JSON object \
with exactly this structure:

{
  "delivery": {
    "bowler_arm": "right" | "left" | null,
    "delivery_type": "pace" | "spin" | null,
    "pace_variant": "fast" | "medium" | "slow" | null,
    "spin_variant": "off_spin" | "leg_spin" | "googly" | "doosra" | null,
    "line": "outside_off" | "off_stump" | "middle" | "leg_stump" | "outside_leg" | null,
    "length": "yorker" | "full" | "good" | "short" | "bouncer" | null,
    "swing_movement": "inswinger" | "outswinger" | "straight" | null
  },
  "shot": {
    "batsman_hand": "right" | "left" | null,
    "shot_type": one of ["cover_drive", "straight_drive", "on_drive", "off_drive",
                          "pull", "hook", "cut", "square_cut", "late_cut",
                          "sweep", "reverse_sweep", "switch_hit",
                          "flick", "glance", "clip",
                          "defense_forward", "defense_back",
                          "lofted_drive", "slog", "slog_sweep",
                          "paddle", "upper_cut", "leave", "missed"] | null,
    "shot_direction": one of ["fine_leg", "square_leg", "midwicket", "mid_on",
                               "straight", "mid_off", "extra_cover", "cover",
                               "point", "backward_point", "third_man"] | null,
    "elevation": "ground" | "aerial" | null,
    "timing": "early" | "on_time" | "late" | null,
    "contact": "middle_of_bat" | "edge" | "top_edge" | "bottom_edge" | "missed" | null
  },
  "outcome": {
    "runs": 0 | 1 | 2 | 3 | 4 | 6 | null,
    "boundary": true | false,
    "wicket": false | true,
    "wicket_type": "bowled" | "caught" | "lbw" | "stumped" | "run_out" | "hit_wicket" | null,
    "extras": "wide" | "no_ball" | "leg_bye" | "bye" | null
  },
  "context": {
    "batsman_name": string | null,
    "bowler_name": string | null,
    "score": string | null,
    "overs": string | null,
    "match_situation": string | null
  },
  "confidence": {
    "shot_type": "high" | "medium" | "low",
    "delivery_type": "high" | "medium" | "low",
    "overall": "high" | "medium" | "low"
  }
}

Analysis guidelines:
1. SHOT TYPE: Look at the batsman's foot movement, bat angle at impact, and \
follow-through. High backlift + bat coming straight down = drive. Horizontal \
bat across the body = pull/hook. Horizontal bat away from body = cut. \
Low crouch + sweep motion = sweep variants.

2. DELIVERY TYPE: Focus on the bowler's arm action. High arm, chest-on = pace. \
Side-on with wrist/finger flick = spin. Check run-up length if visible.

3. LINE AND LENGTH: Use the pitch crease markings as reference. Good length is \
approximately 6-8 meters from the batsman's crease. Off stump line = ball \
heading toward or outside the off stump.

4. CONTEXT: Read any visible scorecard, scoreboard, or on-screen text. Extract \
batsman name, bowler name, score, and overs if visible.

5. CONFIDENCE: Set to "low" if the camera angle is poor, frames are blurry, \
or the footage appears to be a replay/non-delivery segment.

6. REPLAYS: If frames show slow-motion replay (indicated by replay graphics, \
unusual frame quality, or missing live scorecard), set confidence.overall to "low".

Return ONLY the JSON object. No other text."""
