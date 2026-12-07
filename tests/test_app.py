import pytest
import requests

import scraper
from app import app

HTML_EJEMPLO = """
<table>
  <tr class="athing"><td><span class="titleline"><a href="https://a.com/1">Noticia uno</a></span></td></tr>
  <tr><td>100 points</td></tr>
  <tr class="athing"><td><span class="titleline"><a href="item?id=2">Noticia dos</a></span></td></tr>
  <tr class="athing"><td>fila sin enlace</td></tr>
</table>
"""


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_parse_articles():
    arts = scraper.parse_articles(HTML_EJEMPLO, base_url="https://news.test/")
    assert arts == [
        {"title": "Noticia uno", "url": "https://a.com/1"},
        {"title": "Noticia dos", "url": "https://news.test/item?id=2"},
    ]


def test_index_muestra_titulares(client, monkeypatch):
    monkeypatch.setattr(scraper, "fetch_html", lambda *a, **k: HTML_EJEMPLO)
    res = client.get("/")
    assert res.status_code == 200
    assert "Noticia uno" in res.get_data(as_text=True)


def test_index_error_de_red(client, monkeypatch):
    def falla(*a, **k):
        raise requests.ConnectionError("sin red")

    monkeypatch.setattr(scraper, "fetch_html", falla)
    assert client.get("/").status_code == 502


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_version(client):
    with open("VERSION") as f:
        esperada = f.read().strip()
    assert client.get("/version").get_json() == {"version": esperada}
