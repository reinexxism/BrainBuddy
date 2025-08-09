from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil
from datetime import datetime
from routes import ranking

app = FastAPI()
app.include_router(ranking.router, prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for simplicity
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    try:
        # 파일 저장
        filename = datetime.now().strftime("%Y%m%d_%H%M%S_%f") + "_" + file.filename
        file_path = os.path.join(UPLOAD_DIR, filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        print(f"✅ 이미지 저장됨: {file_path}")
        return {"message": "파일 업로드 성공", "filename": filename}
    except Exception as e:
        return {"message": "업로드 실패", "error": str(e)}