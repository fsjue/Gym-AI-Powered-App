"""
MediaPipe Pose landmark indices and joint-angle definitions for form analysis.
See: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
"""
from typing import NamedTuple

# MediaPipe Pose 33 landmarks (0-indexed)
class LandmarkIndex:
    NOSE = 0
    LEFT_SHOULDER = 11
    RIGHT_SHOULDER = 12
    LEFT_ELBOW = 13
    RIGHT_ELBOW = 14
    LEFT_WRIST = 15
    RIGHT_WRIST = 16
    LEFT_HIP = 23
    RIGHT_HIP = 24
    LEFT_KNEE = 25
    RIGHT_KNEE = 26
    LEFT_ANKLE = 27
    RIGHT_ANKLE = 28


# Joint angle = angle at middle point formed by (a, b, c) where b is the vertex
class AngleDef(NamedTuple):
    name: str
    a: int  # landmark index
    b: int
    c: int


# Angles we compute for each lift type (subset; expand as needed)
SQUAT_ANGLES = [
    AngleDef("left_knee", LandmarkIndex.LEFT_HIP, LandmarkIndex.LEFT_KNEE, LandmarkIndex.LEFT_ANKLE),
    AngleDef("right_knee", LandmarkIndex.RIGHT_HIP, LandmarkIndex.RIGHT_KNEE, LandmarkIndex.RIGHT_ANKLE),
    AngleDef("left_hip", LandmarkIndex.LEFT_SHOULDER, LandmarkIndex.LEFT_HIP, LandmarkIndex.LEFT_KNEE),
    AngleDef("right_hip", LandmarkIndex.RIGHT_SHOULDER, LandmarkIndex.RIGHT_HIP, LandmarkIndex.RIGHT_KNEE),
]

DEADLIFT_ANGLES = [
    AngleDef("left_knee", LandmarkIndex.LEFT_HIP, LandmarkIndex.LEFT_KNEE, LandmarkIndex.LEFT_ANKLE),
    AngleDef("right_knee", LandmarkIndex.RIGHT_HIP, LandmarkIndex.RIGHT_KNEE, LandmarkIndex.RIGHT_ANKLE),
    AngleDef("left_hip", LandmarkIndex.LEFT_SHOULDER, LandmarkIndex.LEFT_HIP, LandmarkIndex.LEFT_KNEE),
    AngleDef("right_hip", LandmarkIndex.RIGHT_SHOULDER, LandmarkIndex.RIGHT_HIP, LandmarkIndex.RIGHT_KNEE),
]

BENCH_ANGLES = [
    AngleDef("left_elbow", LandmarkIndex.LEFT_SHOULDER, LandmarkIndex.LEFT_ELBOW, LandmarkIndex.LEFT_WRIST),
    AngleDef("right_elbow", LandmarkIndex.RIGHT_SHOULDER, LandmarkIndex.RIGHT_ELBOW, LandmarkIndex.RIGHT_WRIST),
    AngleDef("left_shoulder", LandmarkIndex.LEFT_HIP, LandmarkIndex.LEFT_SHOULDER, LandmarkIndex.LEFT_ELBOW),
    AngleDef("right_shoulder", LandmarkIndex.RIGHT_HIP, LandmarkIndex.RIGHT_SHOULDER, LandmarkIndex.RIGHT_ELBOW),
]

LIFT_ANGLES = {
    "squat": SQUAT_ANGLES,
    "deadlift": DEADLIFT_ANGLES,
    "bench": BENCH_ANGLES,
}
