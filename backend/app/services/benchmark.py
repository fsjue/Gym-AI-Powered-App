"""
Placeholder benchmark angle sequences per lift type.
Replace with real reference data (e.g. from pro video) later.
Each entry: dict[angle_name, list[float]] — one value per "reference frame".
"""
from __future__ import annotations

# Idealized angles (degrees) over a short rep — e.g. squat: start standing -> bottom -> stand.
# Format: list of frames; each frame is dict of angle_name -> value.
SQUAT_BENCHMARK_ANGLES: dict[str, list[float]] = {
    "left_knee": [175.0, 160.0, 90.0, 85.0, 160.0, 175.0],
    "right_knee": [175.0, 160.0, 90.0, 85.0, 160.0, 175.0],
    "left_hip": [170.0, 150.0, 95.0, 90.0, 150.0, 170.0],
    "right_hip": [170.0, 150.0, 95.0, 90.0, 150.0, 170.0],
}

DEADLIFT_BENCHMARK_ANGLES: dict[str, list[float]] = {
    "left_knee": [175.0, 170.0, 145.0, 170.0, 175.0],
    "right_knee": [175.0, 170.0, 145.0, 170.0, 175.0],
    "left_hip": [170.0, 90.0, 85.0, 90.0, 170.0],
    "right_hip": [170.0, 90.0, 85.0, 90.0, 170.0],
}

BENCH_BENCHMARK_ANGLES: dict[str, list[float]] = {
    "left_elbow": [170.0, 95.0, 85.0, 95.0, 170.0],
    "right_elbow": [170.0, 95.0, 85.0, 95.0, 170.0],
    "left_shoulder": [85.0, 75.0, 70.0, 75.0, 85.0],
    "right_shoulder": [85.0, 75.0, 70.0, 75.0, 85.0],
}

BENCHMARKS: dict[str, dict[str, list[float]]] = {
    "squat": SQUAT_BENCHMARK_ANGLES,
    "deadlift": DEADLIFT_BENCHMARK_ANGLES,
    "bench": BENCH_BENCHMARK_ANGLES,
}


def get_benchmark_angles(lift_type: str) -> dict[str, list[float]]:
    return BENCHMARKS.get(lift_type, SQUAT_BENCHMARK_ANGLES)
