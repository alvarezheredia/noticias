from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL = "https://news.ycombinator.com/"
ITEM_SELECTOR = "tr.athing"                # cada noticia
LINK_SELECTOR = "span.titleline > a"       # el enlace con el titular
USER_AGENT = "NoticiasScraper/0.1 (proyecto educativo)"


def fetch_html(url=URL, timeout=10):
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
    resp.raise_for_status()
    return resp.text


def parse_articles(html, base_url=URL):
    soup = BeautifulSoup(html, "html.parser")
    articles = []
    for item in soup.select(ITEM_SELECTOR):
        link = item.select_one(LINK_SELECTOR)
        if link is None or not link.get("href"):
            continue
        articles.append({
            "title": link.get_text(strip=True),
            "url": urljoin(base_url, link["href"]),
        })
    return articles


if __name__ == "__main__":
    for art in parse_articles(fetch_html())[:5]:
        print(art["title"], "->", art["url"])
