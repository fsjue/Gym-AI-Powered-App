{\rtf1\ansi\ansicpg1252\cocoartf2821
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # Tech Stack & Implementation Details\
\
## Frontend\
- **Framework:** React Native\
- **Camera:** `react-native-vision-camera` (high-frame-rate recording)\
- **Visualization:** `react-native-skia` (skeleton overlays)\
- **State Management:** Zustand\
\
## Backend (Inference Engine)\
- **Runtime:** Python 3.10+ (FastAPI)\
- **CV Library:** MediaPipe (17+ keypoint extraction)\
- **Math/Data:** NumPy, SciPy (for DTW and RMSE)\
- **Deployment:** Docker on Railway\
\
## Infrastructure\
- **Database:** Supabase/PostgreSQL\
- **Storage:** Supabase Storage (RAW video files)\
- **Auth:** Supabase Auth}