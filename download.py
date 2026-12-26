import os, subprocess, requests, re

query = os.environ['QUERY'].strip()
chat_id = os.environ['CHAT_ID']
token = os.environ['BOT_TOKEN']

def send_msg(text):
    requests.post(
        f'https://api.telegram.org/bot{token}/sendMessage',
        data={'chat_id': chat_id, 'text': text}
    )

# /start va /help buyruqlari
if query == '/start':
    send_msg("🎵 Salom! Menga qo'shiq nomini yozing, men topib yuboraman.\n\nMasalan: Shape of You")
    exit(0)

if query == '/help':
    send_msg("🎵 Qanday foydalanish:\n\nShunchaki qo'shiq yoki ijrochi nomini yozing.\nBot SoundCloud'dan qidirib, mp3 yuboradi.")
    exit(0)

# Boshqa buyruqlarni e'tiborsiz qoldirish
if query.startswith('/'):
    exit(0)

# Qidirish va yuklab olish
try:
    result = subprocess.run([
        'yt-dlp', f'scsearch1:{query}',
        '-x', '--audio-format', 'mp3',
        '--audio-quality', '192',
        '-o', 'song.%(ext)s',
        '--print', 'after_move:title'
    ], check=True, capture_output=True, text=True)
    title = result.stdout.strip() or query
except subprocess.CalledProcessError:
    send_msg(f"❌ '{query}' topilmadi. Boshqa nom bilan urinib ko'ring.")
    exit(0)

audio_file = 'song.mp3'
if not os.path.exists(audio_file):
    send_msg("❌ Audio yuklab bo'lmadi.")
    exit(0)

# Fayl nomini tozalash
safe_title = re.sub(r'[^\w\s\-]', '', title).strip()[:50] or 'song'
new_name = f'{safe_title}.mp3'
os.rename(audio_file, new_name)

# Telegram'ga yuborish
with open(new_name, 'rb') as f:
    requests.post(
        f'https://api.telegram.org/bot{token}/sendAudio',
        data={'chat_id': chat_id, 'title': title},
        files={'audio': (new_name, f)}
    )
