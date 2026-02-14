"""
Extract 33 pose landmarks from RGB frames using MediaPipe Pose.
"""
from __future__ import annotations

import numpy as np

try:
    import mediapipe as mp
except ImportError:
    mp = None  # type: ignore

from app.services.constants import LandmarkIndex


def _get_pose():
    if mp is None:
        raise RuntimeError("mediapipe is not installed")
    return mp.solutions.pose.Pose(
        static_image_mode=True,
        model_complexity=1,
        min_detection_confidence=0.5,
    )


def extract_keypoints_from_frame(rgb_image: np.ndarray) -> np.ndarray | None:
    """
    Run MediaPipe Pose on one RGB frame (H, W, 3), uint8.
    Returns (33, 3) array of (x, y, z) in image-normalized coords, or None if no pose.
    """
    pose = _get_pose()
    h, w = rgb_image.shape[:2]
    results = pose.process(rgb_image)
    pose.close()
    if not results.pose_landmarks:
        return None
    out = np.zeros((33, 3), dtype=np.float64)
    for i, lm in enumerate(results.pose_landmarks.landmark):
        out[i, 0] = lm.x
        out[i, 1] = lm.y
        out[i, 2] = lm.z
    return out


def height_scale_from_landmarks(landmarks: np.ndarray) -> float:
    """
    Height scale = distance between shoulder midpoint and hip midpoint (code_patterns: scale by user height).
    landmarks: (33, 3). Returns scale in same units as landmarks (normalized 0–1).
    """
    left_shoulder = landmarks[LandmarkIndex.LEFT_SHOULDER]
    right_shoulder = landmarks[LandmarkIndex.RIGHT_SHOULDER]
    left_hip = landmarks[LandmarkIndex.LEFT_HIP]
    right_hip = landmarks[LandmarkIndex.RIGHT_HIP]
    shoulder_mid = (left_shoulder + right_shoulder) / 2
    hip_mid = (left_hip + right_hip) / 2
    scale = float(np.linalg.norm(shoulder_mid - hip_mid))
    return max(scale, 1e-6)

