import os
from google import genai
from dotenv import load_dotenv
from google.genai.errors import APIError

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_ai_response(user_message: str, chat_history: list):
    try:
        contents = []

        for message in chat_history:
            contents.append({
                "role": "user" if message.sender == "user" else "model",
                "parts": [{"text": message.content}]
            })

        print("CHAT HISTORY SENT TO GEMINI:")

        for message in chat_history:
            print(message.sender, ":", message.content)

        print("TOTAL MESSAGES:", len(contents))

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config={
                "system_instruction": """
                You are Seren AI, a supportive mental wellness companion.
                Communicate with empathy, kindness, and patience.
                Never diagnose medical or mental health conditions.
                Encourage professional help when appropriate.
                """
            }
        )

        print("GEMINI RESPONSE:", response.text)

        if not response.text:
            raise ValueError("Gemini returned an empty response")

        return response.text

    except APIError as error:
        print(f"Gemini API error: {error}")
        raise

    except Exception as error:
        print(f"Gemini error: {error}")
        raise
