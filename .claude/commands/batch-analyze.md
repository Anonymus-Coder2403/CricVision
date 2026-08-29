---
name: batch-analyze
argument-hint: [directory-path]
description: Analyze all video clips in a directory and generate aggregate statistics.
---

Batch analyze all clips in $ARGUMENTS:

1. List all .mp4, .mov, .jpg, .png files in the directory
2. For each file, run the full pipeline (preprocess → analyze → collect)
3. After all files are processed, run the statistician agent
4. Run the reporter agent on the aggregated stats
5. Save results to `sample_data/demo_results.json`
6. Print summary: total deliveries analyzed, runs, wickets, confidence breakdown

Use this to pre-cache demo data before the hackathon presentation.
