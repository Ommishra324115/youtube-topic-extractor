import re


def is_valid_playlist(url):

    pattern = r"(https?://)?(www\.)?(youtube\.com|youtu\.be)/.*list="

    return re.match(pattern, url)