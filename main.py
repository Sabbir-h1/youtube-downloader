import os
import re
from yt_dlp import YoutubeDL

# === CONFIGURATION ===
youtube_urls = [
    'https://www.youtube.com/watch?v=5ZTEjjh7clE',
    'https://www.youtube.com/watch?v=mgT0N3tMP74',
    'https://www.youtube.com/watch?v=9xF9iQiS2Vs',
    'https://www.youtube.com/watch?v=6QYcd7RggNU',
    'https://www.youtube.com/watch?v=gBOHWEgajP0',
    'https://www.youtube.com/watch?v=7sfHgK5t-Ic',
    'https://www.youtube.com/watch?v=SjAw01W9KoU',
    'https://www.youtube.com/watch?v=_MWEapW4PaE'

]

download_format = input('enter floder type mp3 or mp4')  # 'mp3' or 'mp4'
folder_name = input("Enter your folder name")

# Create folder if it doesn't exist
if not os.path.exists(folder_name):
    os.makedirs(folder_name)

# === HELPERS ===
def sanitize_title(title):
    """Remove invalid filename characters"""
    return re.sub(r'[\\/*?:"<>|]', "", title)

# === DOWNLOAD LOOP ===
for url in youtube_urls:
    try:
        print(f"Downloading: {url}")

        if download_format.lower() == 'mp3':
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': os.path.join(folder_name, '%(title)s.%(ext)s'),
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'quiet': False,
                'noplaylist': True
            }
        else:  # mp4
            ydl_opts = {
                'format': 'bestvideo+bestaudio/best',
                'outtmpl': os.path.join(folder_name, '%(title)s.%(ext)s'),
                'merge_output_format': 'mp4',
                'quiet': False,
                'noplaylist': True
            }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

    except Exception as e:
        print(f"Failed to download {url}: {e}")

print("All downloads completed!")
