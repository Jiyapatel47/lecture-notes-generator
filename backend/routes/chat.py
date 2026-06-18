from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.chat_service import (
    ask_lecture_question
)

from backend.utils.file_utils import (
    get_latest_file
)

from backend.services.whisper_service import (
    transcribe_audio
)

router = APIRouter()

class QuestionRequest(BaseModel):
    question: str

@router.post("/ask")
async def ask_question(
    request: QuestionRequest
):

    file_path = get_latest_file()

    transcript = transcribe_audio(
        file_path
    )

    answer = ask_lecture_question(
        transcript,
        request.question
    )

    return {
        "answer": answer
    }