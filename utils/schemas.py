"""Data schemas for CricVision pipeline.

Defines the structure for delivery analysis results and match statistics.
Used for validation and as a reference for the Gemini prompt schema.
"""


def create_empty_analysis(error_reason: str = "unknown") -> dict:
    """Create a skeleton delivery analysis with all fields set to null.

    Used as a fallback when Gemini API fails or returns unparseable data.

    Args:
        error_reason: Description of why analysis failed

    Returns:
        Dict matching DeliveryAnalysis schema with null values
    """
    return {
        "delivery": {
            "bowler_arm": None,
            "delivery_type": None,
            "pace_variant": None,
            "spin_variant": None,
            "line": None,
            "length": None,
            "swing_movement": None,
        },
        "shot": {
            "batsman_hand": None,
            "shot_type": None,
            "shot_direction": None,
            "elevation": None,
            "timing": None,
            "contact": None,
        },
        "outcome": {
            "runs": None,
            "boundary": False,
            "wicket": False,
            "wicket_type": None,
            "extras": None,
        },
        "context": {
            "batsman_name": None,
            "bowler_name": None,
            "score": None,
            "overs": None,
            "match_situation": None,
        },
        "confidence": {
            "shot_type": "low",
            "delivery_type": "low",
            "overall": "low",
        },
        "_error": error_reason,
    }


# Valid enum values for validation
VALID_SHOT_TYPES = [
    "cover_drive", "straight_drive", "on_drive", "off_drive",
    "pull", "hook", "cut", "square_cut", "late_cut",
    "sweep", "reverse_sweep", "switch_hit",
    "flick", "glance", "clip",
    "defense_forward", "defense_back",
    "lofted_drive", "slog", "slog_sweep",
    "paddle", "upper_cut", "leave", "missed",
]

VALID_DIRECTIONS = [
    "fine_leg", "square_leg", "midwicket", "mid_on",
    "straight", "mid_off", "extra_cover", "cover",
    "point", "backward_point", "third_man",
]

VALID_LENGTHS = ["yorker", "full", "good", "short", "bouncer"]

VALID_LINES = ["outside_off", "off_stump", "middle", "leg_stump", "outside_leg"]


def validate_analysis(analysis: dict) -> dict:
    """Validate and sanitize a delivery analysis dict.

    Replaces invalid enum values with None and ensures structure is correct.

    Args:
        analysis: Raw delivery analysis dict from Gemini

    Returns:
        Sanitized delivery analysis dict
    """
    if not isinstance(analysis, dict):
        return create_empty_analysis("Invalid response type")

    # Validate shot type
    shot = analysis.get("shot", {})
    if shot.get("shot_type") and shot["shot_type"] not in VALID_SHOT_TYPES:
        shot["shot_type"] = None

    if shot.get("shot_direction") and shot["shot_direction"] not in VALID_DIRECTIONS:
        shot["shot_direction"] = None

    # Validate delivery
    delivery = analysis.get("delivery", {})
    if delivery.get("length") and delivery["length"] not in VALID_LENGTHS:
        delivery["length"] = None

    if delivery.get("line") and delivery["line"] not in VALID_LINES:
        delivery["line"] = None

    # Ensure outcome.runs is int or None
    outcome = analysis.get("outcome", {})
    if outcome.get("runs") is not None:
        try:
            outcome["runs"] = int(outcome["runs"])
        except (ValueError, TypeError):
            outcome["runs"] = None

    return analysis
