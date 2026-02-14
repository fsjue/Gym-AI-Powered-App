"""
Minimal test: call /analyze with one base64-encoded image (e.g. a person in frame).
Run with: python scripts/test_analyze.py
Requires: server running at http://localhost:8000 (uvicorn app.main:app --reload)
"""
import base64
import sys
from pathlib import Path

# Add backend root so we can import app
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

def main() -> None:
    # Use a tiny 1x1 red pixel as placeholder (will get "no pose detected" — that's ok)
    import numpy as np
    import cv2
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    img[:] = (0, 0, 255)  # BGR red
    _, buf = cv2.imencode(".png", img)
    b64 = base64.b64encode(buf.tobytes()).decode("utf-8")

    import urllib.request
    import json
    req = urllib.request.Request(
        "http://localhost:8000/analyze",
        data=json.dumps({"lift_type": "squat", "frame_images_b64": [b64]}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        out = json.loads(resp.read().decode())
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
