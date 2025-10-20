import re
from datetime import datetime
from pathlib import Path

def sanitize_filename(name: str) -> str:
    name = name.lower()
    name = re.sub(r'\s+', '_', name)
    name = re.sub(r'[^a-z0-9_]', '', name)
    return name

def save_diary_entry(name: str, mood: str, theme: str, reply: str, tip: str) -> str:
    Path("diaries").mkdir(exist_ok=True)
    file_name = f"diaries/{sanitize_filename(name)}_diary.txt"
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
    entry = (
        f"\n---\n{timestamp}\n{name}\nTema: {theme}\nRuh Hali: {mood}\n"
        f"Yanıt:\n{reply}\n\nMeditasyon / Nefes Önerisi:\n{tip}\n"
    )
    with open(file_name, "a", encoding="utf-8") as f:
        f.write(entry)
    return file_name
