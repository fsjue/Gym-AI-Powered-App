# Formaxxing API

FastAPI backend for form analysis (MediaPipe, DTW, RMSE in Phase 2).

## Run locally (no Docker)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

- API: http://localhost:8000  
- Docs: http://localhost:8000/docs  

## Run with Docker

```bash
docker compose up --build
```

## Deploy to Railway

1. Connect repo; set root to `backend` (or use `backend/Dockerfile`).
2. Expose port 8000.
3. No env required for Hello World.
