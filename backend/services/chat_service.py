from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_lecture_question(
    transcript,
    question
):

    prompt = f"""
You are a lecture assistant.

Answer ONLY from the lecture transcript.

If the answer is not found,
say:

"I could not find this information in the lecture."

Lecture Transcript:

{transcript}

Question:

{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text