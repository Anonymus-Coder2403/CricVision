"""CricVision — AI Cricket Analyst

Streamlit dashboard for cricket video/image analysis using Gemini multimodal API.
Extracts delivery details, generates statistics, and produces match reports.

Usage:
    streamlit run app.py
    streamlit run app.py -- --demo   # Demo mode with cached data
"""

import json
import os
import sys
import tempfile

import streamlit as st

from agents.preprocessor import extract_key_frames, process_image, frames_to_pil
from agents.analyzer import analyze_delivery
from agents.statistician import aggregate_deliveries
from agents.reporter import generate_report
from utils.visualizations import draw_wagon_wheel, draw_pitch_map, draw_shot_distribution
from utils.schemas import validate_analysis


def _show_results(stats: dict, deliveries: list, report: str):
    """Render the analysis dashboard."""

    st.divider()

    # Key metrics row
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Runs", stats.get("total_runs", 0))
    m2.metric("Run Rate", stats.get("run_rate", 0))

    fours = stats.get("boundaries", {}).get("fours", 0)
    sixes = stats.get("boundaries", {}).get("sixes", 0)
    m3.metric("Boundaries", f"{fours}×4  {sixes}×6")
    m4.metric("Dot Ball %", f"{stats.get('dot_ball_percentage', 0)}%")

    st.divider()

    # Charts row
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Wagon Wheel")
        fig_wagon = draw_wagon_wheel(stats.get("scoring_zones", {}))
        st.plotly_chart(fig_wagon, use_container_width=True)

    with col2:
        st.subheader("Pitch Map")
        fig_pitch = draw_pitch_map(stats.get("delivery_breakdown", {}))
        st.plotly_chart(fig_pitch, use_container_width=True)

    # Shot distribution
    st.subheader("Shot Distribution")
    fig_shots = draw_shot_distribution(stats.get("shot_distribution", {}))
    st.plotly_chart(fig_shots, use_container_width=True)

    # Match report
    st.subheader("AI Match Report")
    st.write(report)

    # Raw data
    with st.expander("📊 Raw delivery data"):
        st.json(deliveries)

    with st.expander("📈 Full statistics"):
        st.json(stats)

    # Download button
    export = {
        "deliveries": deliveries,
        "stats": stats,
        "report": report,
    }
    st.download_button(
        "💾 Download Results (JSON)",
        data=json.dumps(export, indent=2),
        file_name="cricvision_results.json",
        mime="application/json",
    )


# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="CricVision — AI Cricket Analyst",
    page_icon="🏏",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
st.sidebar.title("🏏 CricVision")
st.sidebar.caption("AI-powered cricket match analysis")

env_key = os.getenv("GEMINI_API_KEY", "")
user_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password",
    help="Get your key from https://aistudio.google.com/apikey",
)
api_key = env_key or user_key

demo_mode = st.sidebar.checkbox(
    "Demo Mode",
    value="--demo" in sys.argv,
    help="Use pre-cached results (no API key needed)",
)

st.sidebar.divider()
st.sidebar.markdown(
    "**Built for:** Build With AI :: Agentic Premier League\n\n"
    "**Stack:** Gemini 3 Flash + OpenCV + Streamlit\n\n"
    "**By:** CricVision Team"
)

# ---------------------------------------------------------------------------
# Main header
# ---------------------------------------------------------------------------
st.title("🏏 CricVision")
st.markdown("Upload delivery clips or images → get detailed cricket statistics powered by Gemini AI")

# ---------------------------------------------------------------------------
# Demo mode: load cached data
# ---------------------------------------------------------------------------
if demo_mode:
    demo_path = os.path.join("sample_data", "demo_results.json")
    if os.path.exists(demo_path):
        with open(demo_path) as f:
            demo_data = json.load(f)

        deliveries = demo_data.get("deliveries", [])
        stats = demo_data.get("stats", {})
        report = demo_data.get("report", "")

        st.success(f"Demo mode: loaded {len(deliveries)} pre-analyzed deliveries")
        _show_results(stats, deliveries, report)

    else:
        st.warning(
            "Demo data not found. Run `/batch-analyze` on sample clips first, "
            "or uncheck Demo Mode and provide an API key."
        )
    st.stop()

# ---------------------------------------------------------------------------
# Upload section
# ---------------------------------------------------------------------------
upload_type = st.radio(
    "Input type",
    ["Video clips", "Images"],
    horizontal=True,
)

if upload_type == "Video clips":
    files = st.file_uploader(
        "Upload delivery clips (10-30 sec each)",
        type=["mp4", "mov", "avi"],
        accept_multiple_files=True,
    )
else:
    files = st.file_uploader(
        "Upload match images",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
    )

# ---------------------------------------------------------------------------
# Analysis pipeline
# ---------------------------------------------------------------------------
if st.button("🔍 Analyze", type="primary", disabled=not files or (not api_key and not demo_mode)):
    if not api_key:
        st.error("Please provide a Gemini API key in the sidebar.")
        st.stop()

    all_deliveries = []
    progress = st.progress(0, text="Starting analysis...")

    for i, file in enumerate(files):
        progress.progress(
            (i) / len(files),
            text=f"Analyzing delivery {i + 1}/{len(files)}: {file.name}",
        )

        with st.spinner(f"Processing {file.name}..."):
            # Save to temp file
            suffix = os.path.splitext(file.name)[1]
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(file.read())
                tmp_path = tmp.name

            try:
                # Agent 1: Preprocess
                if upload_type == "Video clips":
                    frames = extract_key_frames(tmp_path)
                else:
                    frames = process_image(tmp_path)

                pil_frames = frames_to_pil(frames)

                # Agent 2: Analyze with Gemini
                result = analyze_delivery(pil_frames, api_key)
                result = validate_analysis(result)
                all_deliveries.append(result)

            except Exception as e:
                st.error(f"Error processing {file.name}: {e}")

            finally:
                os.unlink(tmp_path)

    progress.progress(1.0, text="Analysis complete!")

    if not all_deliveries:
        st.error("No deliveries were successfully analyzed.")
        st.stop()

    # Agent 3: Aggregate statistics
    with st.spinner("Computing statistics..."):
        stats = aggregate_deliveries(all_deliveries)

    # Agent 4: Generate report
    with st.spinner("Generating match report..."):
        report = generate_report(stats, all_deliveries, api_key)

    # Cache results in session state
    st.session_state["deliveries"] = all_deliveries
    st.session_state["stats"] = stats
    st.session_state["report"] = report

    _show_results(stats, all_deliveries, report)

# Show cached results if available
elif "stats" in st.session_state:
    _show_results(
        st.session_state["stats"],
        st.session_state["deliveries"],
        st.session_state["report"],
    )
