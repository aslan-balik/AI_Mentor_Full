from flask import Flask, render_template, request
import openai, os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        mood = request.form.get("mood")
        theme = request.form.get("theme")

        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Sen bir mentörsün, kısa ve motive edici yanıtlar ver."},
                {"role": "user", "content": f"{name} adlı kişi bugün {mood} hissediyor. Tema: {theme}."}
            ]
        )

        answer = response.choices[0].message.content
        return f"<h2>{answer}</h2>"

    return '''
    <form method="post">
        Adın: <input name="name"><br>
        Bugün nasılsın: <input name="mood"><br>
        Tema: <input name="theme"><br>
        <button type="submit">Gönder</button>
    </form>
    '''

if __name__ == "__main__":
    app.run()
