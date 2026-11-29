#!/usr/bin/env python3
"""Draw the 1024x1024 news poster for Sunday 29 November 2026.

Pure PIL, no network, deterministic output. Run:
    python3 build_poster.py
Writes entry.png beside this script.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W = H = 1024
CREAM = (247, 243, 234)
NAVY = (20, 33, 61)
INK = (28, 30, 36)
MUTED = (92, 96, 106)
CARD = (255, 255, 255)
RULE = (214, 208, 194)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


STORIES = [
    {
        "kicker": "SPAIN · ELECTION",
        "color": (176, 42, 42),
        "headline": "Spain votes, far right eyes power",
        "body": "38m vote Sunday between PM Sanchez and the PP, ahead in "
                "polls with far-right Vox.",
    },
    {
        "kicker": "ISRAEL · POLITICS",
        "color": (36, 84, 150),
        "headline": "Rivals meet on unity government",
        "body": "Netanyahu and Eisenkot meet Sunday at military HQ; "
                "Netanyahu offered him first turn as PM.",
    },
    {
        "kicker": "TAIWAN · CROSS-STRAIT",
        "color": (14, 122, 106),
        "headline": "Taipei tells Beijing: respect the vote",
        "body": "Taipei told Beijing Sunday to respect the vote (DPP 10, "
                "KMT 11); Beijing vowed reunification.",
    },
    {
        "kicker": "PHILIPPINES · AT SEA",
        "color": (18, 110, 160),
        "headline": "Manila challenges Chinese survey ship",
        "body": "Coast Guard: Tan Suo Er Hao surveyed illegally in the EEZ "
                "off Ilocos Norte, ignoring challenges.",
    },
    {
        "kicker": "BANGLADESH · UNREST",
        "color": (140, 82, 20),
        "headline": "Lockdown as Hasina return looms",
        "body": "Awami League began a two-day lockdown Sunday; 120 Border "
                "Guard platoons deployed.",
    },
    {
        "kicker": "SPORT · CRICKET",
        "color": (52, 110, 52),
        "headline": "New Zealand stretch lead over India",
        "body": "NZ bowled India out for 246 and closed day three 133/3, "
                "leading by 243. Jurel made 88.",
    },
]


def draw_masthead(draw):
    draw.rectangle([0, 0, W, 178], fill=NAVY)
    draw.rectangle([0, 178, W, 186], fill=(198, 52, 52))
    draw.text((W / 2, 30), "THE DAY IN ONE IMAGE", font=font(SANS_B, 24),
              fill=(214, 222, 240), anchor="ma")
    draw.text((W / 2, 62), "SUNDAY, 29 NOVEMBER 2026",
              font=font(SERIF_B, 52), fill=(255, 255, 255), anchor="ma")
    draw.text((W / 2, 128), "World news summed up in six stories",
              font=font(SANS, 25), fill=(214, 222, 240), anchor="ma")


def draw_card(draw, story, x, y, w, h, index):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD,
                           outline=RULE, width=2)
    draw.rounded_rectangle([x, y, x + w, y + 12], radius=6,
                           fill=story["color"])
    draw.rectangle([x, y + 6, x + w, y + 12], fill=story["color"])
    pad = 22
    draw.text((x + pad, y + 26), story["kicker"], font=font(SANS_B, 19),
              fill=story["color"])
    draw.text((x + w - pad, y + 24), str(index), font=font(SERIF_B, 30),
              fill=RULE, anchor="ra")
    head_f = font(SANS_B, 28)
    lines = wrap(draw, story["headline"], head_f, w - 2 * pad)
    ty = y + 56
    for line in lines[:2]:
        draw.text((x + pad, ty), line, font=head_f, fill=INK)
        ty += 34
    body_f = font(SANS, 20)
    for line in wrap(draw, story["body"], body_f, w - 2 * pad)[:3]:
        draw.text((x + pad, ty + 6), line, font=body_f, fill=MUTED)
        ty += 26


def draw_footer(draw):
    draw.line([(36, 900), (W - 36, 900)], fill=RULE, width=2)
    draw.text((W / 2, 916),
              "Six stories that happened or were first reported on "
              "Sunday 29 November 2026",
              font=font(SANS_B, 21), fill=INK, anchor="ma")
    draw.text((W / 2, 948),
              "Spain · Israel · Taiwan · Philippines · Bangladesh · "
              "New Zealand v India",
              font=font(SANS, 20), fill=MUTED, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    margin, gap = 36, 16
    card_w = (W - 2 * margin - gap) // 2
    card_h = 218
    top = 206
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (card_w + gap)
        y = top + row * (card_h + gap)
        draw_card(draw, story, x, y, card_w, card_h, i + 1)
    draw_footer(draw)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
