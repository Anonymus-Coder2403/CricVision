---
name: visualization
description: Cricket-specific visualization patterns for wagon wheels, pitch maps, and scoring charts. Auto-applies when working on chart code.
user-invocable: true
---

# Cricket Visualization Skill

## Wagon Wheel
- Polar chart (Plotly Scatterpolar)
- Map field positions to angles (clockwise from fine leg):
  fine_leg=30, square_leg=80, midwicket=100, mid_on=120, straight=180,
  mid_off=240, extra_cover=260, cover=280, point=300, backward_point=315, third_man=330
- Marker size proportional to runs scored in that zone
- Fill area with low-opacity color
- Color: coral (#D85A30) for scoring, gray for dot balls

## Pitch Map
- Vertical rect representing the pitch (22 yards)
- Circles/markers at delivery length positions:
  yorker=0.5, full=2, good=4, short=6.5, bouncer=8
- Circle size = number of deliveries at that length
- Color coding: red=yorker, amber=full, green=good, blue=short, purple=bouncer
- Line indicators: off_stump, middle, leg_stump as vertical dotted lines

## Shot Distribution
- Horizontal bar chart, sorted by frequency descending
- Color-coded by shot category: drives=green, cuts=blue, pulls=amber, defensive=gray
- Show count label at end of each bar

## Color Palette
- Primary: #D85A30 (coral)
- Secondary: #1D9E75 (teal)
- Accent: #378ADD (blue)
- Warning: #EF9F27 (amber)
- Danger: #E24B4A (red)
- Neutral: #888780 (gray)
- Background: transparent (inherit from Streamlit theme)
