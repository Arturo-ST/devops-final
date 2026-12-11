from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hola Mundo - Practica Final DevOps CI/CD - Arturo Sanchez"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)