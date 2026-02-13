"""
Formaxxing API — inference engine for form analysis.
Python 3.10+, FastAPI. CV pipeline (MediaPipe, DTW, RMSE) in later phases.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Formaxxing API",
    description="Quantifying the gap between user gym form and professional benchmarks.",
    version="0.1.0",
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
    """Hello World for Railway/deployment checks."""
    return {"message": "Formaxxing API", "status": "ok"}


@app.get("/health")
def health() -> dict[str, str]:
    """Health check for load balancers and Docker."""
    return {"status": "healthy"}
