"""
Normalize keypoints by height scale: Normalized_Point = (Point - Mean) / Height_Scale.
"""
from __future__ import annotations

import numpy as np

from app.services.keypoints import height_scale_from_landmarks


def normalize_landmarks(landmarks: np.ndarray, height_scale: float | None = None) -> np.ndarray:
    """
    landmarks: (33, 3). If height_scale is None, compute from this frame.
    Returns (33, 3) normalized.
    """
    if height_scale is None:
        height_scale = height_scale_from_landmarks(landmarks)
    mean = np.mean(landmarks, axis=0)
    return (landmarks - mean) / height_scale
