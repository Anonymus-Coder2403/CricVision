"""CricVision FastAPI Server

API layer connecting the React frontend to the 4-agent analysis pipeline.
Handles file uploads, runs the pipeline, and returns structured results.

Run: uvicorn api.main:app --reload --port 8000
"""

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Add project root to path so agents/ is importable
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.preprocessor import extract_key_frames, process_image, frames_to_pil, segment_video
from agents.analyzer import analyze_delivery
from agents.statistician import aggregate_deliveries
from agents.reporter import generate_report
from utils.schemas import validate_analysis, create_empty_analysis

app = FastAPI(
    title="CricVision API",
    description="AI Cricket Match Analysis — Gemini-powered delivery analysis",
    version="1.0.0",
)

# CORS — allow React dev servers
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vite default
        "http://localhost:3000",   # CRA default
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEMO_PATH = Path(__file__).parent.parent / "sample_data" / "demo_results.json"


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    api_key = os.getenv("GEMINI_API_KEY")
    return {
        "status": "healthy",
        "gemini_configured": bool(api_key),
        "demo_available": DEMO_PATH.exists(),
    }


@app.get("/api/demo")
async def get_demo_results():
    """Return pre-cached demo results. No API key needed."""
    if not DEMO_PATH.exists():
        raise HTTPException(
            status_code=404,
            detail="Demo data not found. Run batch-analyze on sample clips first.",
        )
    with open(DEMO_PATH) as f:
        return json.load(f)


@app.post("/api/analyze")
async def analyze_video(file: UploadFile = File(...)):
    """Upload a video clip, run the full 4-agent pipeline.

    Accepts: .mp4, .mov, .avi, .jpg, .jpeg, .png
    Returns: { deliveries: [...], stats: {...}, report: "..." }
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY not configured on server. Set it in .env",
        )

    # Validate file type
    allowed_video = {".mp4", ".mov", ".avi"}
    allowed_image = {".jpg", ".jpeg", ".png"}
    ext = Path(file.filename).suffix.lower()

    if ext not in allowed_video | allowed_image:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {ext}. Use mp4/mov/avi/jpg/png.",
        )

    # Save upload to temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    try:
        # Agent 1: Preprocess
        if ext in allowed_video:
            frames = extract_key_frames(tmp_path)
        else:
            frames = process_image(tmp_path)

        pil_frames = frames_to_pil(frames)

        # Agent 2: Analyze with Gemini
        result = analyze_delivery(pil_frames, api_key)
        result = validate_analysis(result)

        # Agent 3: Aggregate (even single delivery goes through aggregator)
        deliveries = [result]
        stats = aggregate_deliveries(deliveries)

        # Agent 4: Generate report
        report = generate_report(stats, deliveries, api_key)

        return {
            "deliveries": deliveries,
            "stats": stats,
            "report": report,
            "filename": file.filename,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

    finally:
        os.unlink(tmp_path)


@app.post("/api/analyze/batch")
async def analyze_batch(files: list[UploadFile] = File(...)):
    """Upload multiple clips, analyze all, return aggregated results."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY not configured.")

    all_deliveries = []

    for file in files:
        ext = Path(file.filename).suffix.lower()
        allowed = {".mp4", ".mov", ".avi", ".jpg", ".jpeg", ".png"}
        if ext not in allowed:
            continue

        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        try:
            if ext in {".mp4", ".mov", ".avi"}:
                frames = extract_key_frames(tmp_path)
            else:
                frames = process_image(tmp_path)

            pil_frames = frames_to_pil(frames)
            result = analyze_delivery(pil_frames, api_key)
            result = validate_analysis(result)
            all_deliveries.append(result)

        except Exception:
            continue  # Skip failed files, don't crash the batch

        finally:
            os.unlink(tmp_path)

    if not all_deliveries:
        raise HTTPException(status_code=400, detail="No files were successfully analyzed.")

    stats = aggregate_deliveries(all_deliveries)
    report = generate_report(stats, all_deliveries, api_key)

    return {
        "deliveries": all_deliveries,
        "stats": stats,
        "report": report,
        "total_analyzed": len(all_deliveries),
        "total_uploaded": len(files),
    }


@app.post("/api/analyze/compilation")
async def analyze_compilation(file: UploadFile = File(...)):
    """Upload a compilation video, split into segments, analyze each delivery.

    1. Segments the video using scene-cut detection (absdiff threshold)
    2. Runs preprocessor → analyzer on each segment
    3. Filters out low-confidence results (replays, crowd shots)
    4. Aggregates and reports on high/medium confidence deliveries only

    Returns: { summary, deliveries (all), valid_deliveries, stats, report }
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY not configured.")

    ext = Path(file.filename).suffix.lower()
    if ext not in {".mp4", ".mov", ".avi"}:
        raise HTTPException(
            status_code=400,
            detail=f"Compilation endpoint accepts video files only (mp4/mov/avi), got: {ext}",
        )

    with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    seg_dir = tempfile.mkdtemp()

    try:
        # Step 1: Split into segments
        segment_paths = segment_video(tmp_path, output_dir=seg_dir)

        if not segment_paths:
            raise HTTPException(
                status_code=422,
                detail="No valid segments found. The video may have no clean scene cuts, "
                       "or all segments were outside the 2–10s window.",
            )

        # Steps 2–3: Preprocess + Analyze each segment
        all_deliveries = []
        for i, seg_path in enumerate(segment_paths):
            try:
                frames = extract_key_frames(seg_path)
                pil_frames = frames_to_pil(frames)
                result = analyze_delivery(pil_frames, api_key)
                result = validate_analysis(result)
            except Exception as e:
                result = create_empty_analysis(str(e))
            result["_segment"] = i + 1
            all_deliveries.append(result)

        # Step 4: Separate by confidence
        valid_deliveries = [
            d for d in all_deliveries
            if d.get("confidence", {}).get("overall") in ("high", "medium")
        ]
        low_confidence_count = len(all_deliveries) - len(valid_deliveries)

        # Steps 5–6: Aggregate and report on valid deliveries only
        if valid_deliveries:
            stats = aggregate_deliveries(valid_deliveries)
            report = generate_report(stats, valid_deliveries, api_key)
        else:
            stats = aggregate_deliveries([])
            report = "No high or medium confidence deliveries detected. All segments were filtered out."

        return {
            "summary": {
                "total_segments": len(segment_paths),
                "valid_deliveries": len(valid_deliveries),
                "filtered_low_confidence": low_confidence_count,
            },
            "deliveries": all_deliveries,
            "valid_deliveries": valid_deliveries,
            "stats": stats,
            "report": report,
            "filename": file.filename,
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Compilation analysis failed: {str(e)}")

    finally:
        os.unlink(tmp_path)
        shutil.rmtree(seg_dir, ignore_errors=True)


@app.post("/api/analyze/image")
async def analyze_single_image(file: UploadFile = File(...)):
    """Quick single-image analysis. Returns delivery JSON only, no aggregation."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY not configured.")

    ext = Path(file.filename).suffix.lower()
    if ext not in {".jpg", ".jpeg", ".png"}:
        raise HTTPException(status_code=400, detail="Image endpoint accepts jpg/png only.")

    with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    try:
        frames = process_image(tmp_path)
        pil_frames = frames_to_pil(frames)
        result = analyze_delivery(pil_frames, api_key)
        result = validate_analysis(result)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

    finally:
        os.unlink(tmp_path)
