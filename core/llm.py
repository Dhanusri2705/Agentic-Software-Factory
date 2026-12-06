
"""Central Gemini language model interface with retry handling."""

import os
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def generate_response(prompt: str) -> str:
    """Generate an AI response with retries for temporary API errors."""

    if not API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Please configure your .env file."
        )

    client = genai.Client(api_key=API_KEY)

    max_attempts = 3
    retry_delays = [5, 10]

    for attempt in range(max_attempts):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
            )

            if not response.text:
                raise RuntimeError("Gemini returned an empty response.")

            return response.text.strip()

        except Exception as error:
            error_message = str(error).upper()

            temporary_error = (
                "503" in error_message
                or "UNAVAILABLE" in error_message
                or "429" in error_message
                or "RESOURCE_EXHAUSTED" in error_message
            )

            if temporary_error and attempt < max_attempts - 1:
                delay = retry_delays[attempt]

                print(
                    f"\nGemini temporarily unavailable. "
                    f"Retrying in {delay} seconds "
                    f"({attempt + 1}/{max_attempts - 1})..."
                )

                time.sleep(delay)
                continue

            raise

    raise RuntimeError("Gemini request failed after multiple attempts.")
