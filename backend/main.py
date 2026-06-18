from fastapi import FastAPI

from backend.routes.upload import (
    router as upload_router
)

from backend.routes.transcribe import (
    router as transcribe_router
)

from backend.routes.pdf import (
    router as pdf_router
)

from backend.routes.flashcards import (
    router as flashcard_router
)

from backend.routes.chat import (
    router as chat_router
)

from backend.routes.history import (
    router as history_router
)

from backend.database.db import (
    init_db
)

# Create database tables
init_db()

app = FastAPI()

# Register routers
app.include_router(upload_router)
app.include_router(transcribe_router)
app.include_router(pdf_router)
app.include_router(flashcard_router)
app.include_router(chat_router)
app.include_router(history_router)

@app.get("/")
def home():

    return {
        "message": "Lecture Notes Generator API"
    }