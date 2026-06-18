import whisper

model = None

def transcribe_audio(file_path: str):
    global model

    if model is None:
        model = whisper.load_model("tiny")

    result = model.transcribe(
        file_path,
        fp16=False
    )

    return result["text"]