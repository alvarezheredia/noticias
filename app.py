import os

import requests
from flask import Flask, jsonify, render_template

import scraper

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def read_version():
    try:
        with open(os.path.join(BASE_DIR, "VERSION")) as f:
            return f.read().strip()
    except FileNotFoundError:
        return "desconocida"


@app.get("/")
def index():
    version = read_version()
    try:
        articles = scraper.parse_articles(scraper.fetch_html())
    except requests.RequestException as exc:
        return render_template(
            "index.html", articles=[], version=version,
            error=f"No se pudo descargar la fuente: {exc}",
        ), 502
    return render_template("index.html", articles=articles, version=version, error=None)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/version")
def version():
    return jsonify(version=read_version())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
