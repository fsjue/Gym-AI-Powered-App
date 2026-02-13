{\rtf1\ansi\ansicpg1252\cocoartf2821
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # Code Patterns & Math Logic\
\
## Pose Normalization\
Scale keypoints based on user height (distance between hips and shoulders) to eliminate camera distance bias:\
$Normalized\\_Point = \\frac\{Point - Mean\}\{Height\\_Scale\}$\
\
## Alignment Logic\
Use **Dynamic Time Warping (DTW)** to align user frames with "pro benchmark" frames, ensuring a "bottom-of-squat" to "bottom-of-squat" comparison.\
\
## Error Scoring\
Calculate **Root Mean Squared Error (RMSE)** for joint angles:\
$$RMSE = \\sqrt\{\\frac\{1\}\{n\} \\sum_\{i=1\}^\{n\} (Angle_\{user\} - Angle_\{benchmark\})^2\}$$}