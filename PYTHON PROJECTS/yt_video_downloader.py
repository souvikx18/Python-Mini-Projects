import yt_dlp

yt_dlp.YoutubeDL({'format': 'best','outtmpl': '%(title)s.%(ext)s'}).download(['https://youtube.com/shorts/mjMASAgB15s?si=jKntC0Fe3CLnMVsp'])