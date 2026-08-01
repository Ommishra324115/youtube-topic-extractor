import yt_dlp
from services.cleaner import clean_title
from services.cleaner import clean_title, remove_duplicate_titles


def get_playlist_info(url):
    """
    Extract playlist information using yt-dlp
    """

    ydl_opts = {
        "quiet": True,
        "extract_flat": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:

        info = ydl.extract_info(url, download=False)

    playlist = {

        "title": info.get("title"),

        "uploader": info.get("uploader"),

        "thumbnail": info.get("thumbnail"),

        "video_count": len(info.get("entries", [])),

        "videos": []

    }

    for index, video in enumerate(info.get("entries", []), start=1):

        playlist["videos"].append({

            "id": index,

            "title": clean_title(
            video.get("title")
        )

        })
        playlist["videos"] = remove_duplicate_titles(
    playlist["videos"]
)

    return playlist