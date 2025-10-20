from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    response = None
    bg_color = "#ffffff"

    if request.method == "POST":
        name = request.form.get("name", "Ziyaretçi")
        mood = request.form.get("mood")
        theme = request.form.get("theme")

        responses = {
            "mutlu": f"Harika {name}! Enerjini etrafına yaymaya devam et 🌞",
            "uzgun": f"Üzülme {name}, her şey geçer 🌦",
            "yorgun": f"Dinlenmeyi unutma {name}, bedenin de senin kadar kıymetli 💤",
            "motive": f"Harika bir enerjiyle ilerliyorsun {name}! 🚀",
            "stresli": f"Sakin bir nefes al {name}, dengeyi bulacaksın 🌿",
            "huzurlu": f"Ne güzel bir his {name}, huzurun daim olsun 🌸",
            "merakli": f"Merakını canlı tut {name}, öğrenmekten vazgeçme 🔍",
            "neseli": f"Gülümsemeye devam et {name}, bulaşıcı bir enerjin var 😊",
            "sakin": f"Sakinliğinle çevrene denge katıyorsun {name} 🌊"
        }

        bg_colors = {
            "mutlu": "var(--mutlu-card)",
            "uzgun": "var(--uzgun-card)",
            "yorgun": "var(--yorgun-card)",
            "motive": "var(--motive-card)",
            "stresli": "var(--stresli-card)",
            "huzurlu": "var(--huzurlu-card)",
            "merakli": "var(--merakli-card)",
            "neseli": "var(--neseli-card)",
            "sakin": "var(--sakin-card)"
        }

        response = responses.get(mood, f"Hoş geldin {name} 🌈")
        bg_color = bg_colors.get(mood, "#ffffff")

        if theme:
            bg_color = theme

    return render_template("index.html", response=response, bg_color=bg_color)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
