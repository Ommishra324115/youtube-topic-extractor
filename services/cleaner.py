import re


def clean_title(title):
    """
    Clean YouTube video titles before sending them to AI.
    """

    if not title:
        return ""

    # Remove Lecture, Lec
    title = re.sub(r'(?i)\b(lecture|lec)\s*[-:]?\s*\d+\b', '', title)

    # Remove Part
    title = re.sub(r'(?i)\bpart\s*[-:]?\s*\d+\b', '', title)

    # Remove Episode
    title = re.sub(r'(?i)\bepisode\s*\d+\b', '', title)

    # Remove Day
    title = re.sub(r'(?i)\bday\s*\d+\b', '', title)

    # Remove years
    title = re.sub(r'\b(2020|2021|2022|2023|2024|2025|2026)\b', '', title)

    # Remove hashtags
    title = re.sub(r'#\d+', '', title)

    # Remove words
    remove_words = [
        "Hindi",
        "English",
        "Complete Course",
        "Full Course",
        "Crash Course",
        "Tutorial",
        "Playlist",
        "Roadmap",
        "Beginners",
        "Beginner",
        "Advanced",
        "Latest"
    ]

    for word in remove_words:

        title = re.sub(
            rf'(?i)\b{re.escape(word)}\b',
            '',
            title
        )

    # Remove brackets
    title = re.sub(r'\(.*?\)', '', title)
    title = re.sub(r'\[.*?\]', '', title)

    # Remove symbols
    title = re.sub(r'[|:_]', ' ', title)

    # Replace multiple -
    title = re.sub(r'-+', ' ', title)

    # Remove multiple spaces
    title = re.sub(r'\s+', ' ', title)

    return title.strip()

def remove_duplicate_titles(videos):
    """
    Remove duplicate video titles.
    """

    seen = set()

    cleaned = []

    for video in videos:

        title = video["title"].lower()

        if title not in seen:

            seen.add(title)

            cleaned.append(video)

    return cleaned