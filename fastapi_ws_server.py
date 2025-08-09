from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import uvicorn
import numpy as np
import cv2
import time

app = FastAPI()

@app.websocket("/ws/focus")
async def websocket_endpoint(websocket: WebSocket):
  await websocket.accept()
  print("클라이언트 연결됨!")

  frame_count = 0
  start_time = time.time()

  try:
        while True:
            img_bytes = await websocket.receive_bytes()

            # 바이트 데이터를 OpenCV 이미지로 디코딩
            nparr = np.frombuffer(img_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if img is not None:
                frame_count += 1
                print(f"📷 프레임 {frame_count}개 수신됨 / 해상도: {img.shape[1]}x{img.shape[0]}")
            else:
                print("❌ 이미지 디코딩 실패")

            # 10초마다 FPS 출력
            if time.time() - start_time >= 10:
                fps = frame_count / 10
                print(f"🔥 평균 FPS: {fps:.2f}")
                frame_count = 0
                start_time = time.time()
  except WebSocketDisconnect:
        print("🔌 클라이언트 연결 종료됨")