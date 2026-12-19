import base64, json
import cv2
import numpy as np
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from .vision import HandVision

app = FastAPI(title="GestureAI Vision API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
async def health():
    return {"status":"ok","service":"gestureai-vision"}

@app.websocket("/ws/vision")
async def vision_socket(ws: WebSocket):
    await ws.accept()
    vision = HandVision()
    try:
        while True:
            try:
                data = json.loads(await ws.receive_text())
                raw = base64.b64decode(data["frame"].split(",",1)[-1])
                frame = cv2.imdecode(np.frombuffer(raw,np.uint8),cv2.IMREAD_COLOR)
                if frame is None:
                    await ws.send_json({"error":"Invalid image frame"})
                    continue
                hands = vision.process(frame)
                await ws.send_json({"hands":hands,"hand_count":len(hands)})
            except (ValueError,KeyError,json.JSONDecodeError) as exc:
                await ws.send_json({"error":f"Invalid frame payload: {exc}"})
    except WebSocketDisconnect:
        pass
    finally:
        vision.close()
