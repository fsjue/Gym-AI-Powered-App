"""
Request/response schemas for form analysis.
"""
from typing import Literal

from pydantic import BaseModel, Field

LiftType = Literal["squat", "deadlift", "bench"]


class Point2D(BaseModel):
    x: float
    y: float


class Point3D(Point2D):
    z: float


class KeypointFrame(BaseModel):
    """Keypoints for one frame (33 MediaPipe Pose landmarks)."""
    frame_index: int
    landmarks: list[Point3D] = Field(..., min_length=33, max_length=33)


class JointAngleFrame(BaseModel):
    """Named joint angles for one frame (degrees)."""
    frame_index: int
    angles: dict[str, float]  # e.g. {"left_knee": 95.2, "right_knee": 92.1}


class AnalyzeFramesRequest(BaseModel):
    """Request to analyze user frames; benchmark can be preloaded per lift type."""
    lift_type: LiftType
    frame_images_b64: list[str] = Field(..., min_length=1, description="Base64-encoded RGB images (one per frame)")


class AnalyzeFramesResponse(BaseModel):
    """Result of form analysis."""
    lift_type: LiftType
    rmse_score: float = Field(..., description="Overall RMSE of joint angles (degrees)")
    angle_rmse: dict[str, float] = Field(default_factory=dict, description="RMSE per joint angle name")
    frames_aligned: int
    message: str = "ok"
