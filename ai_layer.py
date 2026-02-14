import os
import openai

# Set your API key
openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_response(prompt: str) -> str:
    """
    Generates a response using OpenAI's Chat API (latest client).
    """
    response = openai.chat.completions.create(
        model="gpt-4o-mini",  # or another model
        messages=[{"role": "user", "content": prompt}]
    )
    # Return the assistant's reply
    return response.choices[0].message.content
