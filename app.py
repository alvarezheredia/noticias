import requests
from flask import Flask, jsonify, render_template

import scraper

app = Flask(__name__)


@app.get("/")
def index():
    try:
        articles = scraper.parse_articles(scraper.fetch_html())
    except requests.RequestException as exc:
        return render_template("index.html", articles=[], error=f"No se pudo descargar la fuente: {exc}"), 502
    return render_template("index.html", articles=articles, error=None)


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
