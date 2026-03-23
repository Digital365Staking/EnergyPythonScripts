#bash
# yt-dlp "https://www.youtube.com/watch?v=VIDEO_ID"
# yt-dlp -x --audio-format mp3 "https://www.youtube.com/watch?v=VIDEO_ID"
# https://www.youtube.com/playlist?list=PLuDzz4eZF3UPY4y9ony-6bLVO5xk8fjTI

import yt_dlp
import os


print("Current working directory:", os.getcwd())


url = "https://www.youtube.com/watch?v=B8aKY_n5i_U"


#ydl_opts = {
#   'format': 'bestaudio',          # Best audio quality, no conversion
#   'outtmpl': 'downloaded_audio.%(ext)s',  # Keep original extension
#}

ydl_opts = {
    'format': 'bestvideo+bestaudio/best',
    'merge_output_format': 'mp4',
    'outtmpl': 'downloaded_video.%(ext)s',
    'noplaylist': True,
    'nocheckcertificate': True,
    'verbose': True,
    'http_headers': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                      '(KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'
    },
    'geo_bypass': True
}

#ydl_opts = {
#    'format': 'bestvideo+bestaudio/best',  # Get highest quality available
#    'merge_output_format': 'mp4',          # Ensure mp4 output (good for editing)
#    'outtmpl': 'twitter_video.%(ext)s',    # Save as twitter_video.mp4
#}


with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])


print("Audio downloaded successfully (original format, no conversion).")



