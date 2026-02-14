"""
Full CV pipeline: decode frames -> extract keypoints -> normalize -> angles -> DTW align -> RMSE.
"""
from __future__ import annotations

import base64
from typing import Literal

import numpy as np
import cv2

from app.services.keypoints import extract_keypoints_from_frame
from app.services.normalize import normalize_landmarks
from app.services.angles import frames_to_angle_sequences
from app.services.dtw_align import align_angle_sequences
from app.services.rmse import rmse_from_aligned
from app.services.benchmark import get_benchmark_angles

LiftType = Literal["squat", "deadlift", "bench"]


def b64_to_rgb(b64: str) -> np.ndarray:
    """Decode base64 image to RGB numpy (H, W, 3) uint8."""
    # Tolerate copy-paste: data URL prefix, whitespace, missing padding
    if "," in b64:
        b64 = b64.split(",", 1)[1]
    b64 = b64.strip().replace("\n", "").replace("\r", "").replace(" ", "")
    pad = (4 - (len(b64) % 4)) % 4
    b64 += "=" * pad
    raw = base64.b64decode(b64, validate=True)
    buf = np.frombuffer(raw, dtype=np.uint8)
    img = cv2.imdecode(buf, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Invalid image data")
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)


def run_pipeline(lift_type: LiftType, frame_images_b64: list[str]) -> dict:
    """
    Run full pipeline. Returns dict with rmse_score, angle_rmse, frames_aligned, message.
    """
    if not frame_images_b64:
        return {
            "lift_type": lift_type,
            "rmse_score": 0.0,
            "angle_rmse": {},
            "frames_aligned": 0,
            "message": "No frames provided",
        }
    # Decode and extract keypoints
    landmarks_list: list[np.ndarray] = []
    for b64 in frame_images_b64:
        rgb = b64_to_rgb(b64)
        kp = extract_keypoints_from_frame(rgb)
        if kp is None:
            continue
        norm = normalize_landmarks(kp)
        landmarks_list.append(norm)
    if not landmarks_list:
        return {
            "lift_type": lift_type,
            "rmse_score": 0.0,
            "angle_rmse": {},
            "frames_aligned": 0,
            "message": "No pose detected in any frame",
        }
    # User angle sequences
    user_angles = frames_to_angle_sequences(landmarks_list, lift_type)
    benchmark_angles = get_benchmark_angles(lift_type)
    # Align and RMSE
    aligned = align_angle_sequences(user_angles, benchmark_angles)
    overall_rmse, per_angle_rmse = rmse_from_aligned(aligned)
    n_frames = len(landmarks_list)
    return {
        "lift_type": lift_type,
        "rmse_score": round(overall_rmse, 4),
        "angle_rmse": {k: round(v, 4) for k, v in per_angle_rmse.items()},
        "frames_aligned": n_frames,
        "message": "ok",
    }
