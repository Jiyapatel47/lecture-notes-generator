from fastapi import APIRouter

from backend.services.whisper_service import (
    transcribe_audio
)

from backend.services.flashcard_service import (
    generate_flashcards
)

from backend.utils.file_utils import (
    get_latest_file
)

router = APIRouter()

@router.post("/generate-flashcards")
async def flashcards():

    file_path = get_latest_file()

    if not file_path:
        return {
            "error": "No uploaded file found"
        }

    print("\n========== FLASHCARD DEBUG ==========")
    print("FILE PATH:", file_path)

    transcript = transcribe_audio(file_path)

    print("\nTRANSCRIPT:")
    print(transcript)

    print("\nTRANSCRIPT LENGTH:")
    print(len(transcript))

    flashcards = generate_flashcards(transcript)

    print("\nFLASHCARDS:")
    print(flashcards)

    print("=====================================\n")

    return {
        "flashcards": flashcards
    }