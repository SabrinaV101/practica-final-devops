import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hola Mundo desde Python - Practica Final DevOps!</h1>"


@app.route("/saludo")
def saludo():
    return "<h1>Bienvenido a la Practica Final de DevOps!</h1>"


if __name__ == "__main__":
    # Render le indica el puerto con la variable PORT; si no existe, usa 5000.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
