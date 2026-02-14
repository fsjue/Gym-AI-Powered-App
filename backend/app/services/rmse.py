"""
RMSE = sqrt( (1/n) * sum((angle_user - angle_benchmark)^2) ) for joint angles.
"""
from __future__ import annotations

import numpy as np


def rmse_pairs(pairs: list[tuple[float, float]]) -> float:
    """Pairs of (user, benchmark). Returns RMSE in same units (degrees)."""
    if not pairs:
        return 0.0
    diff = np.array([u - b for u, b in pairs], dtype=np.float64)
    return float(np.sqrt(np.mean(diff ** 2)))


def rmse_from_aligned(aligned: dict[str, list[tuple[float, float]]]) -> tuple[float, dict[str, float]]:
    """
    aligned: angle_name -> list of (user, bench) pairs.
    Returns (overall_rmse, per_angle_rmse).
    Overall = mean of per-angle RMSEs (or 0 if empty).
    """
    per_angle: dict[str, float] = {}
    for name, pairs in aligned.items():
        per_angle[name] = rmse_pairs(pairs)
    if not per_angle:
        return 0.0, {}
    overall = float(np.mean(list(per_angle.values())))
    return overall, per_angle
