import os, subprocess, requests

query = os.environ['QUERY']
chat_id = os.environ['CHAT_ID']
token = os.environ['BOT_TOKEN']

subprocess.run([
    'yt-dlp', f'ytsearch1:{query}',
    '-x', '--audio-format', 'mp3',
    '--audio-quality', '192',
    '-o', 'song.%(ext)s'
], check=True)

audio_file = 'song.mp3'
if not os.path.exists(audio_file):
    raise Exception("Yuklab olish muvaffaqiyatsiz")

with open(audio_file, 'rb') as f:
    requests.post(
        f'https://api.telegram.org/bot{token}/sendAudio',
        data={'chat_id': chat_id},
        files={'audio': f}
    )
