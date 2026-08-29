"""Agent 3: Statistician — Aggregate delivery-level data into match statistics."""


def aggregate_deliveries(deliveries: list[dict]) -> dict:
    """Compute match statistics from individual delivery analyses.

    Args:
        deliveries: List of delivery analysis dicts from the analyzer

    Returns:
        Aggregated match statistics dict
    """
    stats = {
        "total_runs": 0,
        "total_balls": 0,
        "boundaries": {"fours": 0, "sixes": 0},
        "wickets": 0,
        "extras": {"wides": 0, "no_balls": 0, "leg_byes": 0, "byes": 0},
        "dot_balls": 0,
        "shot_distribution": {},
        "scoring_zones": {},
        "delivery_breakdown": {},
        "line_breakdown": {},
        "run_rate": 0.0,
        "dot_ball_percentage": 0.0,
        "boundary_percentage": 0.0,
        "batsmen": {},
        "bowlers": {},
    }

    for d in deliveries:
        # Skip low-confidence results
        confidence = _safe_get(d, "confidence", "overall")
        if confidence == "low":
            continue

        stats["total_balls"] += 1

        # Outcome
        runs = _safe_get(d, "outcome", "runs") or 0
        stats["total_runs"] += runs

        if runs == 0 and not _safe_get(d, "outcome", "extras"):
            stats["dot_balls"] += 1
        if runs == 4 and _safe_get(d, "outcome", "boundary"):
            stats["boundaries"]["fours"] += 1
        if runs == 6:
            stats["boundaries"]["sixes"] += 1
        if _safe_get(d, "outcome", "wicket"):
            stats["wickets"] += 1

        # Extras
        extra = _safe_get(d, "outcome", "extras")
        if extra and extra in stats["extras"]:
            stats["extras"][extra.replace(" ", "_") + "s"] = (
                stats["extras"].get(extra.replace(" ", "_") + "s", 0) + 1
            )

        # Shot distribution
        shot = _safe_get(d, "shot", "shot_type")
        if shot:
            stats["shot_distribution"][shot] = stats["shot_distribution"].get(shot, 0) + 1

        # Scoring zones (wagon wheel data)
        direction = _safe_get(d, "shot", "shot_direction")
        if direction and runs > 0:
            stats["scoring_zones"][direction] = stats["scoring_zones"].get(direction, 0) + runs

        # Delivery breakdown (pitch map data)
        length = _safe_get(d, "delivery", "length")
        if length:
            stats["delivery_breakdown"][length] = (
                stats["delivery_breakdown"].get(length, 0) + 1
            )

        # Line breakdown
        line = _safe_get(d, "delivery", "line")
        if line:
            stats["line_breakdown"][line] = stats["line_breakdown"].get(line, 0) + 1

        # Per-batsman stats
        batsman = _safe_get(d, "context", "batsman_name")
        if batsman:
            if batsman not in stats["batsmen"]:
                stats["batsmen"][batsman] = {"runs": 0, "balls": 0, "boundaries": 0}
            stats["batsmen"][batsman]["runs"] += runs
            stats["batsmen"][batsman]["balls"] += 1
            if runs >= 4:
                stats["batsmen"][batsman]["boundaries"] += 1

        # Per-bowler stats
        bowler = _safe_get(d, "context", "bowler_name")
        if bowler:
            if bowler not in stats["bowlers"]:
                stats["bowlers"][bowler] = {"runs": 0, "balls": 0, "wickets": 0}
            stats["bowlers"][bowler]["runs"] += runs
            stats["bowlers"][bowler]["balls"] += 1
            if _safe_get(d, "outcome", "wicket"):
                stats["bowlers"][bowler]["wickets"] += 1

    # Derived metrics
    total_balls = max(stats["total_balls"], 1)
    overs = total_balls / 6
    stats["run_rate"] = round(stats["total_runs"] / max(overs, 0.1), 2)
    stats["dot_ball_percentage"] = round((stats["dot_balls"] / total_balls) * 100, 1)

    total_boundaries = stats["boundaries"]["fours"] + stats["boundaries"]["sixes"]
    stats["boundary_percentage"] = round((total_boundaries / total_balls) * 100, 1)

    return stats


def _safe_get(d: dict, *keys) -> any:
    """Safely navigate nested dict keys, returning None on missing keys."""
    current = d
    for key in keys:
        if not isinstance(current, dict):
            return None
        current = current.get(key)
    return current
