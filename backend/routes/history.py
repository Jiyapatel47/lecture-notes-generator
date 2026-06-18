from fastapi import APIRouter

from backend.database.db import (
    get_all_lectures,
    get_lecture_by_id
)

router = APIRouter()


@router.get("/history")
async def history():

    lectures = get_all_lectures()

    return {
        "lectures": lectures
    }


@router.get("/history/{lecture_id}")
async def lecture_details(
    lecture_id: int
):

    lecture = get_lecture_by_id(
        lecture_id
    )

    if not lecture:

        return {
            "error": "Lecture not found"
        }

    return {
        "id": lecture[0],
        "title": lecture[1],
        "transcript": lecture[2],
        "notes": lecture[3],
        "flashcards": lecture[4]
    }
