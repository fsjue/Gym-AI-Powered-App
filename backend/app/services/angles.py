"""
Compute joint angles (degrees) from 33 landmark coordinates.
Angle at vertex b formed by points a, b, c.
"""
from __future__ import annotations

import numpy as np

from app.services.constants import AngleDef, LIFT_ANGLES


def angle_at_vertex(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    """Angle at b in degrees (0–180). a, b, c are (3,) or (2,) arrays."""
    ba = a - b
    bc = c - b
    cos_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-9)
    cos_angle = np.clip(cos_angle, -1.0, 1.0)
    return float(np.degrees(np.arccos(cos_angle)))


def angles_for_frame(landmarks: np.ndarray, angle_defs: list[AngleDef]) -> dict[str, float]:
    """Compute each defined angle for one frame. landmarks: (33, 3)."""
    out: dict[str, float] = {}
    for ad in angle_defs:
        a = landmarks[ad.a, :3]
        b = landmarks[ad.b, :3]
        c = landmarks[ad.c, :3]
        out[ad.name] = angle_at_vertex(a, b, c)
    return out


def frames_to_angle_sequences(
    list_of_landmarks: list[np.ndarray],
    lift_type: str,
) -> dict[str, list[float]]:
    """
    list_of_landmarks: list of (33, 3) per frame.
    Returns dict mapping angle name -> list of values (one per frame).
    """
    angle_defs = LIFT_ANGLES.get(lift_type, LIFT_ANGLES["squat"])
    names = [ad.name for ad in angle_defs]
    sequences: dict[str, list[float]] = {n: [] for n in names}
    for lm in list_of_landmarks:
        row = angles_for_frame(lm, angle_defs)
        for n in names:
            sequences[n].append(row[n])
    return sequences
