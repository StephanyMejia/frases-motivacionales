from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route("/")
def inicio():
    url = "https://zenquotes.io/api/random"
    respuesta = requests.get(url)
    datos = respuesta.json()

    frase = datos[0]["q"]
    autor = datos[0]["a"]

    return render_template("index.html", frase=frase, autor=autor)

if __name__ == "__main__":
    app.run(debug=True)