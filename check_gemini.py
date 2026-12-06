
from core.llm import generate_response

try:
    print("Testing Gemini connection...")

    response = generate_response(
        "Explain what an AI agent is in two simple sentences."
    )

    print("\nGemini Response:")
    print(response)

    print("\nGemini connection successful!")

except Exception as error:
    print("\nConnection failed:")
    print(error)
