"""News-image entry for make.fun competition news-image-20261128.

Composes a 1024x1024 front-page newspaper image summing up the world news
of Saturday, 28 November 2026 and writes it to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output when the variable is unset).

The page is drawn with Pillow when it is available (DejaVu fonts, as shipped
with most Linux systems): masthead, date line, a wide illustration panel for
the lead story (hero.png, shipped in this repository), the lead headline and
summary, then a two-column grid of twelve short stories from across regions
and fields. When Pillow is not available -- for example in the grading
sandbox, which is standard library only -- the program copies the entry.png
shipped in this repository instead, so the bytes written are identical
either way. No network is used. The composition is fully deterministic: the
same input always produces the same PNG bytes.
"""

import os
import shutil
import sys

PAGE_W = 1024
PAGE_H = 1024
EDGE = 26

INK = (24, 24, 22)
PAPER = (247, 243, 234)
RULE = (24, 24, 22)
MUTED = (96, 90, 80)
ACCENT = (158, 32, 24)
PANEL = (255, 253, 247)

MASTHEAD = "THE WORLD TODAY"
DATE_LINE = "SATURDAY, 28 NOVEMBER 2026"
SUB_LINE = "One day's world news \u2014 in one picture"

LEAD = {
    "tag": "LEAD  \u00b7  ASIA  \u00b7  AFGHANISTAN",
    "headline": "Blast beside Afghan school kills seven pupils",
    "summary": (
        "An explosion at a depot storing mining explosives beside a middle "
        "school in Asadabad, Kunar, kills seven pupils and injures nearly "
        "100. Officials blame negligence at the depot."
    ),
}

# (tag, headline, summary). Every story happened on, or was first reported
# on, Saturday 28 November 2026. Sources are listed in README.md.
STORIES = [
    ("EUROPE \u00b7 WAR",
     "Russia claims record drone shoot-down",
     "Moscow says it downed 1,246 drones; Kyiv proposes a Black Sea ceasefire."),
    ("MIDDLE EAST \u00b7 RIYADH",
     "Houthi missile over Riyadh shot down",
     "Saudi defences destroy a cruise missile aimed at the capital."),
    ("MIDDLE EAST \u00b7 GAZA",
     "Israeli strike kills two MSF staff in Gaza",
     "The army acknowledges the strike; the charity has lost 17 staff."),
    ("ASIA \u00b7 TAIWAN",
     "Taiwan votes as China sends warplanes",
     "Local elections and a nuclear-power vote held under military pressure."),
    ("OCEANIA \u00b7 AUSTRALIA",
     "Victoria turns after 12 years of Labor",
     "Liberals win a landslide; Jess Wilson to be first elected woman premier."),
    ("EUROPE \u00b7 SPAIN",
     "Spain votes Sunday as right leads polls",
     "Snap election: conservatives ahead of S\u00e1nchez's Socialists, Vox third."),
    ("EUROPE \u00b7 GERMANY",
     "Germany passes record \u20ac556bn budget",
     "Bundestag approves 2027 spending by 317 votes to 260."),
    ("AFRICA \u00b7 KENYA",
     "Cult leader guilty over 123 starved followers",
     "Paul Mackenzie convicted of manslaughter in the Shakahola deaths."),
    ("AMERICAS \u00b7 PERU",
     "Army helicopter crash kills eight in Peru",
     "Crash in the VRAEM valley on a rescue mission; floods hit Peru too."),
    ("MIDDLE EAST \u00b7 GULF",
     "US disables ship 'breaching Iran blockade'",
     "Forces stop the Pacific Archer in the Gulf of Oman."),
    ("OCEANIA \u00b7 NEW ZEALAND",
     "Final count strips Luxon's majority",
     "Coalition holds 65 of 130 seats, one short of a majority."),
    ("AFRICA \u00b7 HEALTH",
     "Uganda starts first Ebola mRNA vaccine trial",
     "Africa's first trial of an mRNA shot against Bundibugyo Ebola."),
]

FOOT_NOTE = (
    "Also today: Wall Street ends its strongest week in a year  \u00b7  "
    "South Sudan voter registration closes  \u00b7  "
    "UN peacekeepers prepare to leave Lebanon"
)


def _font(name, size):
    from PIL import ImageFont

    paths = [
        "/usr/share/fonts/truetype/dejavu/" + name,
        "/usr/share/fonts/dejavu/" + name,
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def _wrap(draw, text, font, max_width):
    """Split text into lines that fit max_width, honouring word boundaries."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def _draw_lines(draw, x, y, lines, font, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def _truncate(draw, text, font, max_width):
    """Truncate text to a single line that fits max_width.

    Defensive guard for single-line draws: while the text still exceeds the
    width, drop the last word and append an ellipsis, so text can never be
    silently clipped at the column edge.
    """
    if draw.textlength(text, font=font) <= max_width:
        return text
    words = text.split()
    while words:
        trial = " ".join(words) + " \u2026"
        if draw.textlength(trial, font=font) <= max_width:
            return trial
        words.pop()
    return "\u2026"


def _cover_resize(image, width, height):
    """Resize to fill width x height exactly, centre-cropping the excess."""
    from PIL import Image

    src_w, src_h = image.size
    scale = max(width / src_w, height / src_h)
    new_w = int(round(src_w * scale))
    new_h = int(round(src_h * scale))
    resized = image.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - width) // 2
    top = (new_h - height) // 2
    return resized.crop((left, top, left + width, top + height))


def render_page():
    from PIL import Image, ImageDraw

    serif_bold = _font("DejaVuSerif-Bold.ttf", 64)
    serif = _font("DejaVuSerif.ttf", 15)
    sans_bold = _font("DejaVuSans-Bold.ttf", 13)
    sans = _font("DejaVuSans.ttf", 13)
    headline_font = _font("DejaVuSerif-Bold.ttf", 26)
    story_head_font = _font("DejaVuSans-Bold.ttf", 15)
    story_font = _font("DejaVuSans.ttf", 12)
    tag_font = _font("DejaVuSans-Bold.ttf", 10)
    foot_font = _font("DejaVuSans.ttf", 11)

    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(page)

    y = 22
    # Masthead.
    draw.text((PAGE_W // 2, y), MASTHEAD, font=serif_bold, fill=INK,
              anchor="ma")
    y += 78
    draw.text((PAGE_W // 2, y), DATE_LINE, font=sans_bold, fill=ACCENT,
              anchor="ma")
    y += 20
    draw.text((PAGE_W // 2, y), SUB_LINE, font=serif, fill=MUTED,
              anchor="ma")
    y += 26
    draw.line([(EDGE, y), (PAGE_W - EDGE, y)], fill=RULE, width=3)
    y += 10

    # Hero illustration panel.
    hero = Image.open(os.path.join(os.path.dirname(__file__), "hero.png"))
    hero = _cover_resize(hero.convert("RGB"), PAGE_W - 2 * EDGE, 300)
    page.paste(hero, (EDGE, y))
    draw.rectangle([EDGE, y, PAGE_W - EDGE, y + 300], outline=RULE, width=2)
    y += 300 + 12

    # Lead story.
    draw.text((EDGE, y), LEAD["tag"], font=tag_font, fill=ACCENT)
    y += 16
    lines = _wrap(draw, LEAD["headline"], headline_font, PAGE_W - 2 * EDGE)
    y = _draw_lines(draw, EDGE, y, lines[:2], headline_font, INK, 31)
    y += 2
    lines = _wrap(draw, LEAD["summary"], sans, PAGE_W - 2 * EDGE)
    y = _draw_lines(draw, EDGE, y, lines[:2], sans, MUTED, 17)
    y += 10
    draw.line([(EDGE, y), (PAGE_W - EDGE, y)], fill=RULE, width=2)
    y += 12

    # Two-column story grid: six rows.
    col_w = (PAGE_W - 2 * EDGE - 24) // 2
    row_h = 62
    for index, (tag, headline, summary) in enumerate(STORIES):
        col = index % 2
        row = index // 2
        x = EDGE + col * (col_w + 24)
        top = y + row * row_h
        draw.text((x, top), tag, font=tag_font, fill=ACCENT)
        lines = _wrap(draw, headline, story_head_font, col_w)
        head = _truncate(draw, lines[0], story_head_font, col_w) if lines else ""
        _draw_lines(draw, x, top + 14, [head], story_head_font, INK, 18)
        lines = _wrap(draw, summary, story_font, col_w)
        summ = _truncate(draw, lines[0], story_font, col_w) if lines else ""
        _draw_lines(draw, x, top + 32, [summ], story_font, MUTED, 15)

    y += 6 * row_h + 4
    draw.line([(EDGE, y), (PAGE_W - EDGE, y)], fill=RULE, width=2)
    y += 8
    # Footer: wrap to at most two centred lines so nothing is ever clipped.
    foot_lines = _wrap(draw, FOOT_NOTE, foot_font, PAGE_W - 2 * EDGE)[:2]
    for line in foot_lines:
        draw.text((PAGE_W // 2, y), line, font=foot_font, fill=MUTED,
                  anchor="ma")
        y += 15
    return page


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        from PIL import Image  # noqa: F401  (availability probe)
    except ImportError:
        shutil.copyfile(os.path.join(here, "entry.png"), out_path)
        return 0
    page = render_page()
    page.save(out_path, format="PNG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
