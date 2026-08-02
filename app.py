from flask import (
    Flask,
    render_template,
    request,
    send_file
)

import os

from utils.validators import is_valid_playlist

from services.youtube_service import get_playlist_info

from services.ai_service import extract_topics

from services.notes_service import generate_notes

from services.pdf_service import generate_pdf

app = Flask(__name__)

# Store the last analyzed playlist
latest_playlist = None


@app.route("/", methods=["GET", "POST"])
def home():

    global latest_playlist

    if request.method == "POST":

        playlist_url = request.form.get("playlist")

        # Validate URL
        if not is_valid_playlist(playlist_url):

            return render_template(
                "index.html",
                error="Please enter a valid YouTube Playlist URL."
            )

        try:

            # Extract playlist
            playlist = get_playlist_info(playlist_url)

            # Extract titles
            titles = [video["title"] for video in playlist["videos"]]

            # Get AI data for titles
            ai_data = extract_topics(titles)

            # Handle AI service errors
            if isinstance(ai_data, dict) and "error" in ai_data:
                return render_template(
                    "index.html",
                    error="AI service is temporarily unavailable because the API quota has been reached. Please try again later."
                )

            playlist["ai"] = ai_data

            # Save for PDF download
            latest_playlist = playlist

            return render_template(
                "result.html",
                playlist=playlist
            )

        except Exception as e:

            print(e)

            return render_template(
                "index.html",
                error=str(e)
            )

    return render_template("index.html")


# ----------------------------
# AI Notes
# ----------------------------

@app.route("/notes")
def notes():

    topic = request.args.get("topic")

    if not topic:

        return "Topic not found."

    notes = generate_notes(topic)

    return render_template(
        "notes.html",
        topic=topic,
        notes=notes
    )


# ----------------------------
# Download PDF
# ----------------------------

@app.route("/download_pdf")
def download_pdf():

    global latest_playlist

    if latest_playlist is None:

        return "No playlist analyzed yet."

    filename = "playlist_report.pdf"

    generate_pdf(
        latest_playlist,
        filename
    )

    return send_file(
        filename,
        as_attachment=True
    )


# ----------------------------
# Run Server
# ----------------------------

if __name__ == "__main__":

    app.run(debug=True)