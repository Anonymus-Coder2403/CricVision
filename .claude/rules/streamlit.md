---
paths:
  - "app.py"
  - "utils/visualizations.py"
---

# Streamlit Rules

- Use `st.set_page_config(page_title="CricVision", layout="wide")` as first call
- API key via `st.sidebar.text_input("Gemini API Key", type="password")`
- Demo mode: check `--demo` flag or `st.session_state.demo_mode`
- Always show `st.spinner()` during Gemini calls
- Use `st.columns(2)` for wagon wheel + pitch map side by side
- Use `st.metric()` for key stats (runs, run rate, boundaries, dot %)
- Charts via Plotly `st.plotly_chart(fig, use_container_width=True)`
- Raw JSON in `st.expander("Raw delivery data")` — hidden by default
- Cache results in `st.session_state` to avoid re-analysis on rerun
