# GestureAI Vision

Real-time hand-gesture recognition using a webcam, MediaPipe, OpenCV, FastAPI WebSockets, and React.

## Features
- Live hand landmark tracking (up to two hands).
- Gesture labels: Open Palm, Fist, Peace, Pointing, Thumbs Up/Down, OK/Pinch, and L-shape.
- Live finger count and gesture event history.
- Browser-based camera preview and connection status.
- Optional virtual mouse is disabled by default; no input automation runs unless explicitly enabled in code.

## Requirements
- Python 3.11 recommended.
- Node.js 20+ and npm.
- A webcam.

## Run on Windows
Double-click `start_windows.bat`, or run the backend and frontend separately:

```powershell
# Terminal 1
cd backend
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Terminal 2
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The API health endpoint is http://127.0.0.1:8000/health.

## Architecture
The browser captures webcam frames and sends JPEG frames over a WebSocket to FastAPI. MediaPipe processes each frame on the local machine and returns hand landmarks, finger counts, and gesture labels. The React UI renders the results.

## Privacy
Video frames are processed by the local backend. This project does not upload camera data to a cloud service. Keep the backend bound to localhost unless you understand the network exposure.

## Troubleshooting
- If MediaPipe cannot install, use Python 3.11 (64-bit) and recreate the virtual environment.
- Grant camera permission to your browser.
- If port 8000 or 5173 is occupied, stop the other process or change the configured port in the start script and frontend WebSocket URL.
