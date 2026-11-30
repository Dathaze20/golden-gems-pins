"""Adds any new Golden Gems stories from the Medium RSS feed to pins.csv."""
import csv
import re
import urllib.request
import xml.etree.ElementTree as ET

FEED = "https://medium.com/feed/@dathaze20"
NS = {"content": "http://purl.org/rss/1.0/modules/content/"}


def slug_of(link):
    path = link.split("?")[0].rstrip("/").split("/")[-1]
    return re.sub(r"-[0-9a-f]{10,12}$", "", path)[:80]


def main():
    req = urllib.request.Request(FEED, headers={"User-Agent": "golden-gems-pins"})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())

    with open("pins.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    known = {r["slug"] for r in rows}

    added = 0
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        html = item.findtext("content:encoded", default="", namespaces=NS)
        img = re.search(r'<img[^>]+src="([^"]+)"', html)
        if not (title and link and img):
            continue
        slug = slug_of(link)
        if slug in known:
            continue
        rows.append({"slug": slug, "image": img.group(1).rstrip("/").split("/")[-1], "title": title})
        known.add(slug)
        added += 1
        print("added", slug)

    if added:
        with open("pins.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["slug", "image", "title"], quoting=csv.QUOTE_ALL)
            w.writeheader()
            w.writerows(rows)
    print("new stories:", added)


if __name__ == "__main__":
    main()
