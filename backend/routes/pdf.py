import json
from fastapi import APIRouter

from backend.services.whisper_service import (
    transcribe_audio
)

from backend.services.gemini_service import (
    generate_notes
)

from backend.services.pdf_service import (
    create_pdf
)

from backend.utils.file_utils import (
    get_latest_file
)

from backend.database.db import save_lecture

from backend.services.flashcard_service import (
    generate_flashcards
)

router = APIRouter()


@router.post("/generate-pdf")
async def generate_pdf():

    file_path = get_latest_file()

    transcript = transcribe_audio(
        file_path
    )

    notes = generate_notes(
        transcript
    )

    pdf_path = create_pdf(
        notes
    )

    flashcards = generate_flashcards(
    transcript
    )

    save_lecture(
    title=file_path.split("\\")[-1],
    transcript=transcript,
    notes=notes,
    flashcards=json.dumps(flashcards)
    )
    
    return {
        "message": "PDF generated",
        "transcript": transcript,
        "notes": notes,
        "pdf_path": pdf_path
    }