"""
Dynamic Time Warping to align user frame sequence to benchmark frame sequence.
Ensures e.g. bottom-of-squat to bottom-of-squat comparison.
"""
from __future__ import annotations

import numpy as np


def dtw_distance(s1: np.ndarray, s2: np.ndarray) -> float:
    """
    DTW distance between two 1D sequences. s1, s2 are (n,) and (m,) arrays.
    """
    n, m = len(s1), len(s2)
    if n == 0 or m == 0:
        return float("inf")
    d = np.full((n + 1, m + 1), np.inf)
    d[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = abs(float(s1[i - 1]) - float(s2[j - 1]))
            d[i, j] = cost + min(d[i - 1, j], d[i, j - 1], d[i - 1, j - 1])
    return float(d[n, m])


def dtw_align_pairs(s_user: np.ndarray, s_bench: np.ndarray) -> list[tuple[float, float]]:
    """
    Align s_user to s_bench via DTW; return list of (user_val, bench_val) for aligned pairs.
    Uses backtracking to get the warping path, then pairs by index.
    """
    n, m = len(s_user), len(s_bench)
    if n == 0 or m == 0:
        return []
    d = np.full((n + 1, m + 1), np.inf)
    d[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = abs(float(s_user[i - 1]) - float(s_bench[j - 1]))
            d[i, j] = cost + min(d[i - 1, j], d[i, j - 1], d[i - 1, j - 1])
    # Backtrack
    i, j = n, m
    pairs: list[tuple[float, float]] = []
    while i >= 1 and j >= 1:
        pairs.append((float(s_user[i - 1]), float(s_bench[j - 1])))
        if d[i - 1, j - 1] <= d[i - 1, j] and d[i - 1, j - 1] <= d[i, j - 1]:
            i, j = i - 1, j - 1
        elif d[i - 1, j] <= d[i, j - 1]:
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    return pairs


def align_angle_sequences(
    user_angles: dict[str, list[float]],
    benchmark_angles: dict[str, list[float]],
) -> dict[str, list[tuple[float, float]]]:
    """
    For each angle name, align user to benchmark via DTW; return aligned pairs.
    user_angles / benchmark_angles: dict mapping angle_name -> list of values per frame.
    """
    aligned: dict[str, list[tuple[float, float]]] = {}
    for name in user_angles:
        if name not in benchmark_angles:
            continue
        u = np.array(user_angles[name], dtype=np.float64)
        b = np.array(benchmark_angles[name], dtype=np.float64)
        aligned[name] = dtw_align_pairs(u, b)
    return aligned
