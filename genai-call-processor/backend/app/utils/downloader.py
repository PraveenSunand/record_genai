import requests
import os

def download_audio(url, audio_dir, index):
    file_path = os.path.join(audio_dir, f"audio_{index}.mp3")
    r = requests.get(url)

    with open(file_path, "wb") as f:
        f.write(r.content)

    return file_path
