import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_notes(topic):

    prompt = f"""
Create detailed study notes.

Topic:

{topic}

Generate:

1. Introduction

2. Definition

3. Explanation

4. Important Points

5. Real Life Example

6. Advantages

7. Interview Questions

Return clean markdown.
"""

    response = client.models.generate_content(
        model="models/gemini-flash-latest",
        contents=prompt
    )

    return response.text