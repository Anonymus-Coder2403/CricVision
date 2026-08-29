"""Cricket-specific visualizations for CricVision dashboard.

Generates Plotly figures for wagon wheels, pitch maps, shot distributions,
and scoring progression charts.
"""

import plotly.graph_objects as go

# Field position angles (degrees, clockwise from fine leg)
ZONE_ANGLES = {
    "fine_leg": 30,
    "square_leg": 80,
    "midwicket": 100,
    "mid_on": 120,
    "straight": 180,
    "mid_off": 240,
    "extra_cover": 260,
    "cover": 280,
    "point": 300,
    "backward_point": 315,
    "third_man": 330,
}

# Pitch length positions (meters from batsman's end, 0-10 scale)
LENGTH_POSITIONS = {
    "yorker": 0.5,
    "full": 2.0,
    "good": 4.0,
    "short": 6.5,
    "bouncer": 8.0,
}

# Color palette
COLORS = {
    "primary": "#D85A30",
    "secondary": "#1D9E75",
    "accent": "#378ADD",
    "amber": "#EF9F27",
    "red": "#E24B4A",
    "purple": "#7F77DD",
    "gray": "#888780",
}

LENGTH_COLORS = {
    "yorker": COLORS["red"],
    "full": COLORS["amber"],
    "good": COLORS["secondary"],
    "short": COLORS["accent"],
    "bouncer": COLORS["purple"],
}


def draw_wagon_wheel(scoring_zones: dict) -> go.Figure:
    """Draw a cricket wagon wheel showing runs scored in each direction.

    Args:
        scoring_zones: Dict mapping direction names to total runs

    Returns:
        Plotly Figure with polar scatter chart
    """
    if not scoring_zones:
        return _empty_figure("No scoring data available")

    angles, runs, labels = [], [], []
    for zone, total_runs in scoring_zones.items():
        if zone in ZONE_ANGLES:
            angles.append(ZONE_ANGLES[zone])
            runs.append(total_runs)
            labels.append(f"{zone.replace('_', ' ')}: {total_runs} runs")

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=runs,
        theta=angles,
        mode="markers+lines",
        marker=dict(size=12, color=COLORS["primary"]),
        line=dict(color=COLORS["primary"], width=1.5),
        fill="toself",
        fillcolor="rgba(216, 90, 48, 0.12)",
        text=labels,
        hoverinfo="text",
        name="Runs",
    ))

    max_r = max(runs) if runs else 10
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, max_r + 2], showticklabels=True),
            angularaxis=dict(direction="clockwise", rotation=0),
        ),
        showlegend=False,
        height=420,
        margin=dict(t=30, b=30, l=40, r=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )

    return fig


def draw_pitch_map(delivery_breakdown: dict) -> go.Figure:
    """Draw a pitch map showing where deliveries landed by length.

    Args:
        delivery_breakdown: Dict mapping length names to ball counts

    Returns:
        Plotly Figure with pitch map visualization
    """
    if not delivery_breakdown:
        return _empty_figure("No delivery data available")

    fig = go.Figure()

    # Draw pitch outline
    fig.add_shape(
        type="rect",
        x0=-0.6, x1=0.6, y0=-0.5, y1=10.5,
        line=dict(color="rgba(120,110,90,0.4)", width=1),
        fillcolor="rgba(210, 190, 150, 0.15)",
    )

    # Draw crease lines
    for y in [0, 10]:
        fig.add_shape(
            type="line",
            x0=-0.8, x1=0.8, y0=y, y1=y,
            line=dict(color="rgba(120,110,90,0.6)", width=1.5),
        )

    # Draw stump markers
    for x in [-0.12, 0, 0.12]:
        fig.add_shape(
            type="line",
            x0=x, x1=x, y0=-0.3, y1=0.3,
            line=dict(color="rgba(80,70,60,0.5)", width=2),
        )

    # Plot delivery markers
    for length, count in delivery_breakdown.items():
        if length in LENGTH_POSITIONS:
            y = LENGTH_POSITIONS[length]
            color = LENGTH_COLORS.get(length, COLORS["gray"])
            fig.add_trace(go.Scatter(
                x=[0],
                y=[y],
                mode="markers+text",
                marker=dict(
                    size=min(count * 10 + 14, 60),
                    color=color,
                    opacity=0.7,
                    line=dict(color=color, width=1),
                ),
                text=[str(count)],
                textposition="middle center",
                textfont=dict(color="white", size=11, family="Arial"),
                name=f"{length} ({count})",
                hovertext=f"{length}: {count} deliveries",
                hoverinfo="text",
            ))

    fig.update_layout(
        xaxis=dict(range=[-1.8, 1.8], visible=False, fixedrange=True),
        yaxis=dict(range=[-1, 11], visible=False, fixedrange=True, scaleanchor="x"),
        height=420,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.12, x=0.5, xanchor="center"),
        margin=dict(t=20, b=60, l=20, r=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )

    return fig


def draw_shot_distribution(shot_distribution: dict) -> go.Figure:
    """Draw a horizontal bar chart of shot type frequencies.

    Args:
        shot_distribution: Dict mapping shot types to counts

    Returns:
        Plotly Figure with horizontal bar chart
    """
    if not shot_distribution:
        return _empty_figure("No shot data available")

    # Sort by frequency
    sorted_shots = sorted(shot_distribution.items(), key=lambda x: x[1], reverse=True)
    names = [s[0].replace("_", " ").title() for s in sorted_shots]
    counts = [s[1] for s in sorted_shots]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=names,
        x=counts,
        orientation="h",
        marker=dict(color=COLORS["secondary"], opacity=0.85),
        text=counts,
        textposition="outside",
    ))

    fig.update_layout(
        xaxis=dict(title="Count"),
        yaxis=dict(autorange="reversed"),
        height=max(200, len(names) * 36 + 60),
        margin=dict(t=20, b=40, l=120, r=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )

    return fig


def _empty_figure(message: str) -> go.Figure:
    """Create an empty figure with a centered message."""
    fig = go.Figure()
    fig.add_annotation(
        text=message,
        xref="paper", yref="paper",
        x=0.5, y=0.5,
        showarrow=False,
        font=dict(size=14, color=COLORS["gray"]),
    )
    fig.update_layout(
        height=300,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig
