from fastapi import APIRouter
from backend.services.whisper_service import transcribe_audio
from backend.services.gemini_service import generate_notes
from backend.utils.file_utils import get_latest_file

router = APIRouter()

@router.post("/transcribe")
async def transcribe():

    file_path = get_latest_file()

    if not file_path:
        return {
            "error": "No uploaded file found"
        }

    transcript = transcribe_audio(file_path)

    notes = generate_notes(transcript)

    return {
        "transcript": transcript,
        "notes": notes
    }