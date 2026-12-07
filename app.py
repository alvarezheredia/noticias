from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return "<h1>Recolector de noticias</h1><p>Próximamente...</p>"


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
