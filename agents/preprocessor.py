"""Agent 1: Preprocessor — Extract key frames from video, crop scorecard region."""

import cv2
import numpy as np
from pathlib import Path
from PIL import Image


def extract_key_frames(video_path: str, num_frames: int = 5) -> list[np.ndarray]:
    """Extract evenly-spaced key frames from a delivery video clip.

    Args:
        video_path: Path to .mp4, .mov, or .avi file
        num_frames: Number of frames to extract (default 5)

    Returns:
        List of RGB numpy arrays
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError(f"Cannot open video: {video_path}")

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total_frames == 0:
        cap.release()
        raise ValueError(f"Video has no frames: {video_path}")

    num_frames = min(num_frames, total_frames)
    indices = np.linspace(0, total_frames - 1, num_frames, dtype=int)

    frames = []
    for idx in indices:
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ret, frame = cap.read()
        if ret:
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame_rgb = _resize_if_needed(frame_rgb)
            frames.append(frame_rgb)

    cap.release()

    if not frames:
        raise ValueError(f"Could not read any frames from: {video_path}")

    return frames


def process_image(image_path: str) -> list[np.ndarray]:
    """Load a single image and return as a list of one frame.

    Args:
        image_path: Path to .jpg, .png, or .jpeg file

    Returns:
        List containing one RGB numpy array
    """
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Cannot read image: {image_path}")

    frame_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    frame_rgb = _resize_if_needed(frame_rgb)
    return [frame_rgb]


def crop_scorecard(frame: np.ndarray, ratio: float = 0.15) -> np.ndarray:
    """Crop the scorecard region from the bottom of a frame.

    Args:
        frame: RGB numpy array
        ratio: Fraction of frame height to crop from bottom (default 0.15)

    Returns:
        Cropped RGB numpy array containing the scorecard region
    """
    h, w = frame.shape[:2]
    return frame[int(h * (1 - ratio)):, :]


def frames_to_pil(frames: list[np.ndarray]) -> list[Image.Image]:
    """Convert numpy frames to PIL Images for Gemini API.

    Args:
        frames: List of RGB numpy arrays

    Returns:
        List of PIL Image objects
    """
    return [Image.fromarray(frame) for frame in frames]


def segment_video(
    video_path: str,
    threshold: float = 30.0,
    min_seconds: float = 2.0,
    max_seconds: float = 10.0,
    output_dir: str = "sample_data",
) -> list[str]:
    """Split a compilation video into individual delivery segments.

    Uses frame-to-frame grayscale absdiff to detect scene cuts.
    Segments shorter than min_seconds or longer than max_seconds are discarded —
    they're likely transition frames, replays, or crowd cutaways.

    Args:
        video_path: Path to the compilation .mp4/.mov/.avi file
        threshold: Mean pixel change (0–255) that marks a scene cut
        min_seconds: Minimum segment duration to keep
        max_seconds: Maximum segment duration to keep
        output_dir: Directory where segment_NNN.mp4 files are written

    Returns:
        List of paths to saved segment files, in order
    """
    # ── Pass 1: detect scene cut frame indices ─────────────────────────────
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError(f"Cannot open video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    cut_points = [0]
    prev_gray = None

    for frame_idx in range(total_frames):
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if prev_gray is not None and cv2.absdiff(gray, prev_gray).mean() > threshold:
            cut_points.append(frame_idx)
        prev_gray = gray

    cap.release()
    cut_points.append(total_frames)

    # ── Filter to segments within the allowed duration window ──────────────
    min_frames = int(min_seconds * fps)
    max_frames = int(max_seconds * fps)

    valid_ranges = [
        (cut_points[i], cut_points[i + 1])
        for i in range(len(cut_points) - 1)
        if min_frames <= cut_points[i + 1] - cut_points[i] <= max_frames
    ]

    if not valid_ranges:
        return []

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    segments = []
    seg_num = 0
    read_pos = 0
    writer = None

    # ── Pass 2: single sequential read, write only valid segments ──────────
    cap = cv2.VideoCapture(video_path)
    try:
        for seg_start, seg_end in valid_ranges:
            # Skip ahead to segment start without decoding
            while read_pos < seg_start:
                cap.grab()
                read_pos += 1

            seg_num += 1
            out_path = str(out_dir / f"segment_{seg_num:03d}.mp4")
            writer = cv2.VideoWriter(out_path, fourcc, fps, (width, height))

            for _ in range(seg_end - seg_start):
                ret, frame = cap.read()
                if not ret:
                    break
                writer.write(frame)
                read_pos += 1

            writer.release()
            writer = None
            segments.append(out_path)
    finally:
        cap.release()
        if writer is not None:
            writer.release()

    return segments


def _resize_if_needed(frame: np.ndarray, max_width: int = 1280) -> np.ndarray:
    """Resize frame if wider than max_width, preserving aspect ratio."""
    h, w = frame.shape[:2]
    if w > max_width:
        scale = max_width / w
        new_w = max_width
        new_h = int(h * scale)
        frame = cv2.resize(frame, (new_w, new_h), interpolation=cv2.INTER_AREA)
    return frame
