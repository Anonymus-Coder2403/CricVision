"""Agent 2: Gemini Analyzer — Send frames to Gemini, get structured delivery analysis."""

import json
import logging
import os
import sys

from google import genai
from google.genai import types
from PIL import Image

from prompts.delivery_prompt import SYSTEM_PROMPT, ANALYSIS_PROMPT
from utils.schemas import create_empty_analysis

logger = logging.getLogger(__name__)


def analyze_delivery(
    frames: list,
    api_key: str | None = None,
) -> dict:
    """Analyze cricket delivery frames using Gemini multimodal API.

    Args:
        frames: List of RGB numpy arrays or PIL Images
        api_key: Gemini API key (falls back to GEMINI_API_KEY env var)

    Returns:
        Structured delivery analysis dict matching DeliveryAnalysis schema
    """
    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        logger.error("No Gemini API key provided")
        return create_empty_analysis("No API key")

    client = genai.Client(api_key=key)

    # Build multimodal content: images + prompt
    content_parts = []
    for i, frame in enumerate(frames):
        if isinstance(frame, Image.Image):
            img = frame
        else:
            img = Image.fromarray(frame)
        content_parts.append(img)
        content_parts.append(f"[Frame {i + 1} of {len(frames)}]")

    content_parts.append(ANALYSIS_PROMPT)

    config = types.GenerateContentConfig(
        temperature=0.1,
        response_mime_type="application/json",
        max_output_tokens=2048,
        system_instruction=SYSTEM_PROMPT,
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=content_parts,
            config=config,
        )
        result = json.loads(response.text)
        logger.info("Gemini analysis successful")
        return result

    except json.JSONDecodeError as e:
        logger.error(f"JSON parse error: {e}")
        print(f"Raw response: {response.text[:500]}", file=sys.stderr)

        # Retry: try to extract JSON from mixed response
        try:
            text = response.text
            start = text.find("{")
            end = text.rfind("}") + 1
            if start >= 0 and end > start:
                return json.loads(text[start:end])
        except Exception:
            pass

        return create_empty_analysis(f"JSON parse error: {e}")

    except Exception as e:
        logger.error(f"Gemini API error: {e}")
        return create_empty_analysis(f"API error: {e}")


def analyze_delivery_batch(
    frames_list: list[list],
    api_key: str | None = None,
) -> list[dict]:
    """Analyze multiple deliveries sequentially.

    Args:
        frames_list: List of frame lists, one per delivery
        api_key: Gemini API key

    Returns:
        List of delivery analysis dicts
    """
    results = []
    for i, frames in enumerate(frames_list):
        logger.info(f"Analyzing delivery {i + 1}/{len(frames_list)}")
        result = analyze_delivery(frames, api_key)
        results.append(result)
    return results
