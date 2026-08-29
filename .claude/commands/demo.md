---
name: demo
description: Launch CricVision in demo mode with pre-cached sample data. No live API calls needed.
---

Set up and run the demo:

1. Check that `sample_data/demo_results.json` exists — if not, warn and exit
2. Verify all dependencies: `pip install -r requirements.txt`
3. Run: `streamlit run app.py -- --demo`
4. Confirm the dashboard loads with pre-cached data
5. Report the local URL

This is for hackathon presentation. Never require a live API key for demo mode.
