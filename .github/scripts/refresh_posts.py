"""Refresh the profile's writing section from the public Tistory feed."""
import html
import json
from pathlib import Path
import re
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

FEED = "https://mingnol2.tistory.com/rss"
MIRROR = "https://api.rss2json.com/v1/api.json?rss_url=https%3A%2F%2Fmingnol2.tistory.com%2Frss"


def get(url):
    request = Request(url, headers={"User-Agent": "AuroraPark profile RSS reader/1.0"})
    with urlopen(request, timeout=15) as response:
        return response.read(4 * 1024 * 1024)


def load_items(url):
    payload = get(url)
    if url == FEED:
        items = ET.fromstring(payload).findall("./channel/item")
        return [(item.findtext("title"), item.findtext("link")) for item in items]
    data = json.loads(payload)
    if data.get("status") != "ok":
        raise ValueError("Feed mirror did not return a feed")
    return [(item.get("title"), item.get("link")) for item in data["items"]]


def render(items):
    lines = []
    seen = set()
    for title, link in items:
        if not title or not link or link in seen:
            continue
        parsed = urlsplit(link)
        if parsed.scheme != "https" or parsed.netloc != "mingnol2.tistory.com":
            continue
        seen.add(link)
        title = " ".join(title.split())
        lines.append(f'<li><a href="{html.escape(link, quote=True)}">{html.escape(title)}</a></li>')
        if len(lines) == 3:
            break
    if not lines:
        raise ValueError("No public Tistory posts found")
    return "<ul>\n" + "\n".join(lines) + "\n</ul>"


def main():
    for source in (FEED, MIRROR):
        try:
            block = render(load_items(source))
            break
        except (OSError, URLError, ValueError, KeyError, ET.ParseError) as error:
            print(f"{urlsplit(source).hostname}: {error}")
    else:
        raise SystemExit("Both sources failed; keeping the existing writing section.")
    path = Path("README.md")
    pattern = r"(<!-- BLOG-POST-LIST:START -->).*?(<!-- BLOG-POST-LIST:END -->)"
    updated, count = re.subn(pattern, lambda m: f"{m[1]}\n{block}\n{m[2]}", path.read_text(), flags=re.S)
    if count != 1:
        raise SystemExit("Expected exactly one blog section.")
    path.write_text(updated)


if __name__ == "__main__":
    main()
