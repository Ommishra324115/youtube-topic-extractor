import os
import json

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_topics(video_titles):

    prompt = f"""
You are an expert course syllabus designer.

Analyze the following YouTube playlist.

Video Titles:

{video_titles}

Return ONLY valid JSON.

Use this exact structure:

{{
    "summary": "A short summary of the playlist.",

    "difficulty": "Beginner",

    "estimated_duration": "40 Hours",

    "prerequisites": [
        "Basic Computer Knowledge"
    ],

    "roadmap": [
        "Introduction",
        "Variables",
        "Operators",
        "Loops",
        "Functions",
        "Object Oriented Programming",
        "Libraries"
    ],

    "topics": {{
        "Python Basics": [
            "Variables",
            "Data Types",
            "Input Output"
        ],

        "Functions": [
            "Functions",
            "Lambda",
            "Recursion"
        ]
    }}
}}

Rules:

1. Return ONLY JSON.
2. Do NOT use Markdown.
3. Do NOT add explanations.
4. Do NOT wrap JSON inside ```json.
5. Group similar video titles together.
"""

    try:

        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt
        )

        text = response.text.strip()

        # Remove markdown if Gemini accidentally returns it
        if text.startswith("```json"):
            text = text[7:]

        if text.startswith("```"):
            text = text[3:]

        if text.endswith("```"):
            text = text[:-3]

        text = text.strip()

        print("\n========== GEMINI RESPONSE ==========\n")
        print(text)
        print("\n=====================================\n")

        data = json.loads(text)

        # Ensure every key exists
        data.setdefault("summary", "")
        data.setdefault("difficulty", "Unknown")
        data.setdefault("estimated_duration", "")
        data.setdefault("prerequisites", [])
        data.setdefault("roadmap", [])
        data.setdefault("topics", {})

        return data

    except json.JSONDecodeError:

        return {
            "summary": "",
            "difficulty": "Unknown",
            "estimated_duration": "",
            "prerequisites": [],
            "roadmap": [],
            "topics": {},
            "raw_response": text
        }
    except Exception as e:

        print("\n========== GEMINI ERROR ==========")
        print(type(e).__name__)
        print(str(e))
        print("==================================\n")

        return {
             "summary": "",
            "difficulty": "Unknown",
            "estimated_duration": "",
             "prerequisites": [],
             "roadmap": [],
            "topics": {},
            "error": str(e)
    }