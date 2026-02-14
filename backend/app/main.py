"""
Formaxxing API — inference engine for form analysis.
Python 3.10+, FastAPI. CV pipeline: MediaPipe keypoints, DTW alignment, RMSE scoring.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.models.schemas import AnalyzeFramesRequest, AnalyzeFramesResponse
from app.services.pipeline import run_pipeline

app = FastAPI(
    title="Formaxxing API",
    description="Quantifying the gap between user gym form and professional benchmarks.",
    version="0.2.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict[str, str]:
    """Hello World for deployment checks."""
    return {"message": "Formaxxing API", "status": "ok"}


@app.get("/health")
def health() -> dict[str, str]:
    """Health check for load balancers and Docker."""
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalyzeFramesResponse)
def analyze_frames(body: AnalyzeFramesRequest) -> AnalyzeFramesResponse:
    """
    Analyze form: extract keypoints from frames, align to benchmark with DTW, return RMSE score.
    Frames are base64-encoded images (JPEG/PNG). Lift type: squat, deadlift, or bench.
    """
    try:
        result = run_pipeline(body.lift_type, body.frame_images_b64)
        return AnalyzeFramesResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {e}")
