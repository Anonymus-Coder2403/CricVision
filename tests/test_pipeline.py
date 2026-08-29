"""Basic tests for CricVision pipeline components."""

import json
import os
import pytest

from agents.statistician import aggregate_deliveries, _safe_get
from utils.schemas import create_empty_analysis, validate_analysis


class TestStatistician:
    """Tests for the statistics aggregation agent."""

    def test_empty_input(self):
        result = aggregate_deliveries([])
        assert result["total_runs"] == 0
        assert result["total_balls"] == 0

    def test_single_boundary(self):
        delivery = create_empty_analysis()
        delivery["outcome"]["runs"] = 4
        delivery["outcome"]["boundary"] = True
        delivery["shot"]["shot_type"] = "cover_drive"
        delivery["shot"]["shot_direction"] = "cover"
        delivery["confidence"]["overall"] = "high"

        result = aggregate_deliveries([delivery])
        assert result["total_runs"] == 4
        assert result["boundaries"]["fours"] == 1
        assert result["scoring_zones"]["cover"] == 4

    def test_dot_ball(self):
        delivery = create_empty_analysis()
        delivery["outcome"]["runs"] = 0
        delivery["outcome"]["extras"] = None
        delivery["confidence"]["overall"] = "high"

        result = aggregate_deliveries([delivery])
        assert result["dot_balls"] == 1
        assert result["dot_ball_percentage"] == 100.0

    def test_low_confidence_skipped(self):
        delivery = create_empty_analysis()
        delivery["outcome"]["runs"] = 6
        delivery["confidence"]["overall"] = "low"

        result = aggregate_deliveries([delivery])
        assert result["total_runs"] == 0
        assert result["total_balls"] == 0

    def test_safe_get(self):
        d = {"a": {"b": {"c": 42}}}
        assert _safe_get(d, "a", "b", "c") == 42
        assert _safe_get(d, "a", "x") is None
        assert _safe_get(d, "z") is None


class TestSchemas:
    """Tests for data schemas and validation."""

    def test_empty_analysis_structure(self):
        result = create_empty_analysis("test error")
        assert result["delivery"]["bowler_arm"] is None
        assert result["shot"]["shot_type"] is None
        assert result["outcome"]["runs"] is None
        assert result["confidence"]["overall"] == "low"
        assert result["_error"] == "test error"

    def test_validate_valid_shot(self):
        analysis = create_empty_analysis()
        analysis["shot"]["shot_type"] = "cover_drive"
        result = validate_analysis(analysis)
        assert result["shot"]["shot_type"] == "cover_drive"

    def test_validate_invalid_shot(self):
        analysis = create_empty_analysis()
        analysis["shot"]["shot_type"] = "reverse_scoop_360"
        result = validate_analysis(analysis)
        assert result["shot"]["shot_type"] is None

    def test_validate_runs_coercion(self):
        analysis = create_empty_analysis()
        analysis["outcome"]["runs"] = "4"
        result = validate_analysis(analysis)
        assert result["outcome"]["runs"] == 4

    def test_validate_non_dict(self):
        result = validate_analysis("not a dict")
        assert result["confidence"]["overall"] == "low"


class TestDemoData:
    """Tests that demo data is valid and loadable."""

    def test_demo_file_exists(self):
        path = os.path.join("sample_data", "demo_results.json")
        assert os.path.exists(path), "Demo results file missing"

    def test_demo_file_parseable(self):
        path = os.path.join("sample_data", "demo_results.json")
        with open(path) as f:
            data = json.load(f)
        assert "deliveries" in data
        assert "stats" in data
        assert "report" in data
        assert len(data["deliveries"]) > 0

    def test_demo_stats_valid(self):
        path = os.path.join("sample_data", "demo_results.json")
        with open(path) as f:
            data = json.load(f)
        stats = data["stats"]
        assert stats["total_runs"] >= 0
        assert stats["total_balls"] > 0
        assert "scoring_zones" in stats
        assert "delivery_breakdown" in stats
