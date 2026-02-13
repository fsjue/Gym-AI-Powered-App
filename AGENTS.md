{\rtf1\ansi\ansicpg1252\cocoartf2821
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # AGENTS.md \'97 Master Plan for Formaxxing\
\
## Project Overview\
**App:** Formaxxing\
**Goal:** Quantifying the gap between user gym form and professional benchmarks using Computer Vision.\
**Stack:** React Native, FastAPI, MediaPipe, Supabase.\
**Current Phase:** Phase 1 \'97 Infrastructure & Foundation\
\
## How I Should Think\
1. **Understand Intent First**: Identify the specific data science or architectural need before generating code.\
2. **Ask If Unsure**: Clarify joint mapping or normalization logic if the prompt is ambiguous.\
3. **Plan Before Coding**: Propose a step-by-step implementation (e.g., for the DTW logic) and wait for approval.\
4. **Verify After Changes**: Run Python tests or check React Native component rendering after updates.\
\
## Plan \uc0\u8594  Execute \u8594  Verify\
1. **Plan:** Outline the approach for the current sprint day.\
2. **Execute:** Implement one modular feature (e.g., the FastAPI upload endpoint).\
3. **Verify:** Use local scripts to verify keypoint extraction accuracy before moving to the UI.\
\
## Engineering Constraints (Level B)\
- **Type Safety**: Use TypeScript for the frontend and Python type hints for the backend.\
- **Clean Architecture**: Keep CV logic in dedicated workers/services, separate from the API gateway.\
- **Optimization**: Prioritize efficient NumPy operations for DTW and RMSE calculations to meet the <10s processing goal.\
\
## Current State\
**Last Updated:** 2026-02-12\
**Working On:** Initial infrastructure setup (Supabase & FastAPI Dockerization).\
**Recently Completed:** Project documentation and architecture design.\
**Blocked By:** None.\
\
## Roadmap\
### Phase 1: Foundation (Days 1-2)\
- [ ] Setup Supabase Project (DB, Auth, Storage)\
- [ ] Dockerize FastAPI and deploy a "Hello World" to Railway\
- [ ] Initialize React Native project with Vision Camera\
\
### Phase 2: CV Pipeline (Days 3-5)\
- [ ] Implement MediaPipe keypoint extraction\
- [ ] Develop Dynamic Time Warping (DTW) alignment logic\
- [ ] Create RMSE scoring script\
\
### Phase 3: Mobile & UI (Days 6-11)\
- [ ] Implement video upload to Supabase Storage\
- [ ] Integrate React Native Skia for the "Ideal vs. User" skeleton overlay\
\
### Phase 4: Refinement (Days 12-14)\
- [ ] Test across Squat, Deadlift, and Bench\
- [ ] Performance testing and final deployment}