# Formaxxing

Quantifying the gap between user gym form and professional benchmarks using Computer Vision.

**Stack:** React Native, FastAPI, MediaPipe, Supabase.

## Phase 1 — What’s in place

### Backend (FastAPI + Docker)

- **Location:** `backend/`
- **Endpoints:** `GET /` (Hello World), `GET /health`
- **Run locally:**  
  `cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8000`
- **Run with Docker:**  
  `cd backend && docker compose up --build`  
  (Requires Docker daemon.)
- **Deploy:** Use `backend/Dockerfile` on Railway; set root to `backend` and expose port 8000.

### Mobile (React Native skeleton)

- **Location:** `mobile/`
- **Structure:** `src/screens/`, `src/components/`, `src/store/`, `src/types/`
- **State:** Zustand (in `package.json`). Vision Camera and Skia to be added in Phase 1/3.
- **Setup:** See `mobile/README.md` — you’ll need to run the React Native CLI once to generate `android/` and `ios/`, or merge them from a fresh `init`.

## Completing Phase 1

**Step-by-step:** see **[docs/PHASE1_COMPLETE.md](docs/PHASE1_COMPLETE.md)** for:

1. Supabase — create project, Auth, Storage bucket, save URL + anon key.
2. Railway — deploy `backend/` with Docker, set root directory, verify `/` and `/health`.
3. React Native — get `android/` and `ios/` (CLI init), then add Vision Camera + permissions and rebuild.

## Docs

- `AGENTS.md` — Roadmap and current phase.
- `agent_docs/tech_stack.md` — Tech stack.
- `agent_docs/product_requirements.md` — P0 features and success metrics.
