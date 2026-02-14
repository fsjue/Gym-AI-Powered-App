# Formaxxing API

FastAPI backend for form analysis. **Phase 2:** MediaPipe keypoint extraction, DTW alignment, RMSE scoring.

## Endpoints

- `GET /` — Hello World  
- `GET /health` — Health check  
- `POST /analyze` — Form analysis: send `lift_type` (squat | deadlift | bench) and `frame_images_b64` (list of base64-encoded JPEG/PNG images). Returns `rmse_score`, `angle_rmse` per joint, and `frames_aligned`.

Example body:
```json
{"lift_type": "squat", "frame_images_b64": ["<base64 string of image 1>", "..."]}
```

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

## Deploy

Use one of these (root directory = `backend`, port 8000). No env required for Hello World.

- **Render:** New Web Service → connect repo → Root Directory `backend`, Environment **Docker**. [Docs](https://render.com/docs/docker).
- **Fly.io:** `cd backend && fly launch --no-deploy` then `fly deploy`. Set `internal_port = 8000` in `fly.toml` if needed.
- **Railway:** Connect repo, set Root Directory to `backend`, expose port 8000.
