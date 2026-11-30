"""Builds tall 1000x1500 Golden Gems pins from the story covers listed in pins.csv."""
import csv
import io
import os
import re
import urllib.request

from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 1500
GOLD = (212, 175, 55)
BG = (12, 12, 12)
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def wrap(draw, text, font, width):
    lines, line = [], ""
    for word in text.split():
        test = (line + " " + word).strip()
        if draw.textlength(test, font=font) <= width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def fit(draw, text, path, max_size, min_size, width, max_lines):
    for size in range(max_size, min_size - 1, -2):
        font = ImageFont.truetype(path, size)
        lines = wrap(draw, text, font, width)
        if len(lines) <= max_lines:
            return font, lines
    font = ImageFont.truetype(path, min_size)
    lines = wrap(draw, text, font, width)[:max_lines]
    lines[-1] = lines[-1].rstrip(".,;:") + "..."
    return font, lines


def centered(draw, lines, font, top, fill, spacing):
    y = top
    for line in lines:
        w = draw.textlength(line, font=font)
        draw.text(((W - w) / 2, y), line, font=font, fill=fill)
        y += font.size + spacing
    return y


def make(slug, image_id, title, out_dir):
    path = os.path.join(out_dir, slug + ".jpg")
    if os.path.exists(path):
        return False
    url = "https://miro.medium.com/v2/resize:fit:1400/" + image_id
    req = urllib.request.Request(url, headers={"User-Agent": "golden-gems-pins"})
    cover = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    head = ImageFont.truetype(SERIF_BOLD, 34)
    centered(d, ["G O L D E N   G E M S"], head, 32, GOLD, 0)

    ch = 660
    ratio = max(W / cover.width, ch / cover.height)
    resized = cover.resize((int(cover.width * ratio) + 1, int(cover.height * ratio) + 1), Image.LANCZOS)
    left = (resized.width - W) // 2
    top = (resized.height - ch) // 2
    img.paste(resized.crop((left, top, left + W, top + ch)), (0, 95))
    d.rectangle([0, 755, W, 761], fill=GOLD)

    title = re.sub(r"\s+", " ", title).strip()
    m = re.match(r"^(.{2,60}?):\s*(.+)$", title)
    name, sub = (m.group(1), m.group(2)) if m else (title, "")
    font, lines = fit(d, name.upper(), SERIF_BOLD, 92, 44, 920, 3)
    y = centered(d, lines, font, 800, GOLD, 10)
    if sub:
        font, lines = fit(d, sub, SERIF, 50, 28, 900, 5)
        centered(d, lines, font, max(y + 30, 1040), (240, 240, 240), 12)

    d.rectangle([0, 1380, W, H], fill=(30, 30, 30))
    centered(d, ["READ THE FULL STORY  >"], ImageFont.truetype(SANS_BOLD, 32), 1395, GOLD, 0)
    centered(d, ["Golden Gems by Abel Arroyo  |  pinterest.com/GoldenGemsChannel"],
             ImageFont.truetype(SANS, 24), 1446, (220, 220, 220), 0)
    img.save(path, "JPEG", quality=85, optimize=True)
    return True


def main():
    out_dir = "pins"
    os.makedirs(out_dir, exist_ok=True)
    made = 0
    with open("pins.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                made += make(row["slug"], row["image"], row["title"], out_dir)
            except Exception as e:  # keep going if one cover fails
                print("skipped", row["slug"], e)
    print("made", made)


if __name__ == "__main__":
    main()
