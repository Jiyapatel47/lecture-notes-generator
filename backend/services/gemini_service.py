from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_notes(transcript):

    prompt = f"""
Convert this lecture transcript into well-structured lecture notes.

Include:

1. Title
2. Main Topics
3. Definitions
4. Key Concepts
5. Important Points
6. Summary

Transcript:
{transcript}
"""

    try:

        print("Using Gemini 2.5 Flash...")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        print("\n========== GEMINI ERROR ==========")
        print(e)
        print("==================================\n")

        if "429" in str(e):

            return """
# ⚠️ Gemini Rate Limit Reached

You have exceeded the free Gemini API quota.

Please wait 30-60 seconds and try again.

If the issue continues, create a new Gemini API key.
"""

        return f"""
# ❌ Notes Generation Failed

Reason:

{str(e)}
"""