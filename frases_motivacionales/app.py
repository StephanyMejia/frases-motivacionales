from flask import Flask, render_template
import random

app = Flask(__name__)

frases = [
    "Nunca te rindas, lo mejor está por venir.",
    "Cada día es una nueva oportunidad.",
    "Confía en ti misma.",
    "Tus sueños valen el esfuerzo.",
    "Lo imposible solo tarda un poco más."
]

@app.route("/")
def inicio():
    frase = random.choice(frases)
    return render_template("index.html", frase=frase)

if __name__ == "__main__":
    app.run(debug=True)