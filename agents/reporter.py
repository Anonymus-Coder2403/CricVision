"""Agent 4: Reporter — Generate natural-language match reports using Gemini."""

import json
import logging
import os

from google import genai
from google.genai import types

logger = logging.getLogger(__name__)

REPORT_PROMPT = """You are an expert cricket commentator writing a post-match analysis.

Based on the following match statistics, write a brief but insightful analysis
(3-4 paragraphs, under 300 words). Be engaging and data-backed — like you're
on air for Star Sports or Sky Cricket.

Statistics:
{stats_json}

Number of deliveries analyzed: {num_deliveries}

Cover these angles:
1. Batting approach — aggressive or measured? Shot selection patterns.
2. Scoring areas — where did the runs come from? Any dominant zones?
3. Bowling effectiveness — what worked, what didn't? Line and length patterns.
4. Key insight — one observation a coach or analyst would care about.

Write in present tense. Use specific numbers from the data. No speculation beyond what the data shows."""


def generate_report(
    stats: dict,
    deliveries: list[dict],
    api_key: str | None = None,
) -> str:
    """Generate a match analysis report from aggregated statistics.

    Args:
        stats: Aggregated match statistics from the statistician
        deliveries: Raw list of delivery analysis dicts
        api_key: Gemini API key

    Returns:
        Natural-language match report string
    """
    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        return _fallback_report(stats)

    client = genai.Client(api_key=key)

    prompt = REPORT_PROMPT.format(
        stats_json=json.dumps(stats, indent=2),
        num_deliveries=len(deliveries),
    )

    config = types.GenerateContentConfig(
        temperature=0.7,
        max_output_tokens=1024,
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=config,
        )
        return response.text

    except Exception as e:
        logger.error(f"Report generation failed: {e}")
        return _fallback_report(stats)


def _fallback_report(stats: dict) -> str:
    """Generate a basic report without Gemini when API is unavailable."""
    runs = stats.get("total_runs", 0)
    balls = stats.get("total_balls", 0)
    rr = stats.get("run_rate", 0)
    fours = stats.get("boundaries", {}).get("fours", 0)
    sixes = stats.get("boundaries", {}).get("sixes", 0)
    wickets = stats.get("wickets", 0)
    dot_pct = stats.get("dot_ball_percentage", 0)

    top_shot = "N/A"
    shot_dist = stats.get("shot_distribution", {})
    if shot_dist:
        top_shot = max(shot_dist, key=shot_dist.get)

    return (
        f"In {balls} deliveries analyzed, {runs} runs were scored at a run rate of {rr}. "
        f"The batting featured {fours} fours and {sixes} sixes, with {wickets} wicket(s) falling. "
        f"The dot ball percentage stood at {dot_pct}%, and the most frequently played shot "
        f"was the {top_shot.replace('_', ' ')}."
    )
