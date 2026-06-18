from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_flashcards(transcript):

    prompt = f"""
Create exactly 10 study flashcards from this lecture.

Return ONLY valid JSON.

Format:

[
    {{
        "question": "Question here",
        "answer": "Answer here"
    }}
]

Transcript:
{transcript}
"""

    try:

        print("Using Gemini 2.5 Flash...")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

    except Exception as e:

        print("\nGemini 2.5 Flash unavailable.")
        print(e)

        try:

            print("\nFalling back to Gemini 2.0 Flash...")

            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )

        except Exception as fallback_error:

            print("\nGemini 2.0 Flash unavailable.")
            print(fallback_error)

            return [
                {
                    "question": "Flashcard generation unavailable",
                    "answer": "Gemini API quota exceeded or service is temporarily unavailable. Please try again later."
                }
            ]

    try:

        raw = response.text.strip()

        print("\n========== GEMINI RESPONSE ==========")
        print(raw)
        print("=====================================\n")

        raw = raw.replace("```json", "")
        raw = raw.replace("```", "")
        raw = raw.strip()

        flashcards = json.loads(raw)

        return flashcards

    except Exception as e:

        print("\nJSON ERROR:")
        print(e)

        return [
            {
                "question": "Flashcard generation unavailable",
                "answer": "Gemini returned an invalid response format. Please try again."
            }
        ]