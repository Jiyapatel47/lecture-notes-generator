from fastapi import APIRouter, UploadFile, File
import shutil
import os

router = APIRouter()

UPLOAD_DIR = "uploads"
LAST_FILE = "uploads/latest.txt"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_audio(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    with open(LAST_FILE, "w") as f:
        f.write(file_path)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "path": file_path
    }