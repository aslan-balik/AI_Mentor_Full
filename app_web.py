from flask import Flask, render_template_string, request
from dotenv import load_dotenv
import os
from openai import OpenAI

from mentor import get_ai_response, get_random_theme_and_tip
from utils import save_diary_entry

load_dotenv()  # .env dosyasını oku
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("HATA: OPENAI_API_KEY ortam değişkeni ayarlı değil. .env dosyasını kontrol et.")

client = OpenAI(api_key=api_key)

app = Flask(__name__)

# HTML şablonu (basit)
HTML_TEMPLATE = """
<!doctype html>
<title>AI Mentor</title>
<h1>AI Mentor - İçsel Rehber</h1>
<form method="post">
  <label>Adınız:</label><br>
  <input type="text" name="name" required><br><br>
  <label>Bugünkü ruh haliniz:</label><br>
  <textarea name="mood" rows="3" cols="30" required></textarea><br><br>
  <input type="submit" value="Gönder">
</form>

{% if reply %}
<hr>
<h2>Seçilen Tema: {{ theme }}</h2>
<h3>AI Mentor'dan Mesaj:</h3>
<p>{{ reply }}</p>
<h3>Meditasyon / Nefes Egzersizi Önerisi:</h3>
<p>{{ tip }}</p>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def index():
    reply = None
    theme = None
    tip = None

    if request.method == "POST":
        name = request.form["name"].strip()
        mood = request.form["mood"].strip()

        theme, tip = get_random_theme_and_tip()
        reply = get_ai_response(client, name, mood, theme)
        save_diary_entry(name, mood, theme, reply, tip)

    return render_template_string(HTML_TEMPLATE, reply=reply, theme=theme, tip=tip)

if __name__ == "__main__":
    app.run(debug=True)
