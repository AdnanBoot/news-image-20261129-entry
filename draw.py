#!/usr/bin/env python3
"""Deterministic broadsheet renderer for news-image-20261129."""

from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

CANVAS_SIZE = 1024
MARGIN_X = 40
COL_GAP = 32
COL_WIDTH = (CANVAS_SIZE - 2 * MARGIN_X - COL_GAP) // 2  # 456 px

IVORY = "#F7F2E7"
NAVY = "#14264C"
BURGUNDY = "#7A1F2B"
TEAL = "#0E6B6B"
MUTED_NAVY = "#3D4C6B"
RULE_COLOR = "#C8BFA8"
PANEL_BG = "#FBF8F1"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SERIF_REG = str(FONT_DIR / "DejaVuSerif.ttf")
SANS_BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")
SANS_REG = str(FONT_DIR / "DejaVuSans.ttf")

STATS_TEXT = (
    "S&P 500 7,297.49 +1.60%  •  Nasdaq +2.31%  •  Dow 50,774.94 +1.18%  •  "
    "Nikkei +2.11%  •  Gold $3,668.50 +3.75%  •  Brent $95.44  •  "
    "Bitcoin $59,325 −0.9%  •  OPEC+ meets today"
)

PANELS = [
    {
        "lead": True,
        "kicker": "ELECTION DAY • MADRID",
        "headline": "Spain votes in snap election with right-wing coalition in reach",
        "body": (
            "38.7 million are eligible to elect 350 seats, with 176 needed for a majority. "
            "Final polls put the PP near 31% and Vox near 18%, projected to pass 176 together "
            "and could bring the far right into government for the first time since Franco."
        ),
    },
    {
        "lead": False,
        "kicker": "TAIWAN • TAIPEI",
        "headline": "KMT wins 11 local posts; voters pass nuclear referendum",
        "body": (
            "The KMT took 11 of 22 mayor and county posts to the DPP's 10, with 1 independent. "
            "Taiwan's nuclear-power referendum passed with 7,434,677 yes votes (62%), "
            "ending the nuclear-free homeland policy."
        ),
    },
    {
        "lead": False,
        "kicker": "HORMUZ • TEHRAN",
        "headline": "Iran says tanker hit a mine in Hormuz; strait stays closed",
        "body": (
            "Iran's navy says a tanker hit a mine and caught fire after three tankers entered "
            "a restricted zone with trackers off. The claim is not independently verified; "
            "Tehran says the strait stays closed."
        ),
    },
    {
        "lead": False,
        "kicker": "ISRAEL • JERUSALEM",
        "headline": "Eisenkot invites Netanyahu to immediate unity-government talks",
        "body": (
            "Gadi Eisenkot invited Prime Minister Benjamin Netanyahu to immediate talks after "
            "a rotating-premiership offer letting Eisenkot lead first. "
            "Talks are reported stalled over the rotation terms."
        ),
    },
    {
        "lead": False,
        "kicker": "AFGHANISTAN • KUNAR",
        "headline": "Mining-explosives blast beside school kills 10, wounds 110",
        "body": (
            "An explosion at a mining-explosives depot next to a school in Asadabad, "
            "Kunar province, killed 10 people — most of them children — and wounded 110."
        ),
    },
    {
        "lead": False,
        "kicker": "SPORT • BOLOGNA",
        "headline": "Spain sweep Great Britain 2-0 to reach Davis Cup final",
        "body": (
            "Rafael Jodar defeated Cameron Norrie 6-2, 7-5 and Carlos Alcaraz beat "
            "Arthur Fery 6-2, 6-1 in Bologna on Saturday to send Spain into the final."
        ),
    },
]

FOOTERS = [
    (
        "GAZA • GAZA CITY",
        "Funerals held for two MSF watchmen killed outside a clinic; MSF staff killed in Gaza now number 17.",
        BURGUNDY,
    ),
    (
        "CYBER • WASHINGTON",
        "Hackers breached Cloud One, the US Air Force's flagship cloud platform, Reuters reported.",
        TEAL,
    ),
]


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size=size)


def text_width(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> float:
    bbox = draw.textbbox((0, 0), text, font=font)
    return float(bbox[2] - bbox[0])


def wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if text_width(draw, candidate, font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit_single_line(
    draw: ImageDraw.ImageDraw,
    text: str,
    font_path: str,
    start_size: int,
    min_size: int,
    max_width: int,
) -> ImageFont.FreeTypeFont:
    for size in range(start_size, min_size - 1, -1):
        font = load_font(font_path, size)
        if text_width(draw, text, font) <= max_width:
            return font
    return load_font(font_path, min_size)


def draw_masthead(draw: ImageDraw.ImageDraw) -> int:
    title_font = load_font(SERIF_BOLD, 48)
    date_font = load_font(SERIF_REG, 15)
    edition_font = load_font(SANS_BOLD, 11)

    title = "WORLD NEWS"
    tw = text_width(draw, title, title_font)
    draw.text(((CANVAS_SIZE - tw) / 2, 22), title, fill=NAVY, font=title_font)

    date_line = "Sunday, 29 November 2026"
    dw = text_width(draw, date_line, date_font)
    draw.text(((CANVAS_SIZE - dw) / 2, 78), date_line, fill=MUTED_NAVY, font=date_font)

    draw.text((MARGIN_X, 82), "MORNING EDITION", fill=BURGUNDY, font=edition_font)
    right_tag = "VERIFIED BRIEF"
    rw = text_width(draw, right_tag, edition_font)
    draw.text((CANVAS_SIZE - MARGIN_X - rw, 82), right_tag, fill=TEAL, font=edition_font)

    y_rule = 104
    draw.line([(MARGIN_X, y_rule), (CANVAS_SIZE - MARGIN_X, y_rule)], fill=NAVY, width=2)
    draw.line([(MARGIN_X, y_rule + 4), (CANVAS_SIZE - MARGIN_X, y_rule + 4)], fill=RULE_COLOR, width=1)
    return y_rule + 10


def draw_stats_bar(draw: ImageDraw.ImageDraw, y_top: int) -> int:
    stats_upper = STATS_TEXT.upper()
    max_w = CANVAS_SIZE - 2 * MARGIN_X - 12
    font = fit_single_line(draw, stats_upper, SANS_BOLD, 12, 9, max_w)
    sw = text_width(draw, stats_upper, font)
    draw.rectangle(
        [(MARGIN_X, y_top), (CANVAS_SIZE - MARGIN_X, y_top + 28)],
        fill=PANEL_BG,
    )
    draw.text(((CANVAS_SIZE - sw) / 2, y_top + 7), stats_upper, fill=NAVY, font=font)
    y_bottom = y_top + 32
    draw.line([(MARGIN_X, y_bottom), (CANVAS_SIZE - MARGIN_X, y_bottom)], fill=NAVY, width=1)
    return y_bottom + 14


def draw_panel(
    draw: ImageDraw.ImageDraw,
    panel: dict,
    x: int,
    y: int,
    width: int,
    height: int,
) -> None:
    is_lead = bool(panel["lead"])
    accent = BURGUNDY if is_lead else TEAL
    pad_x = 12
    inner_w = width - 2 * pad_x

    if is_lead:
        draw.rectangle([(x, y), (x + width, y + height)], fill=PANEL_BG, outline=RULE_COLOR, width=1)
        draw.rectangle([(x, y), (x + width, y + 5)], fill=BURGUNDY)
        cur_y = y + 14

        tag_font = load_font(SANS_BOLD, 10)
        tag_text = "LEAD STORY"
        tag_w = int(text_width(draw, tag_text, tag_font)) + 14
        draw.rectangle([(x + pad_x, cur_y), (x + pad_x + tag_w, cur_y + 18)], fill=BURGUNDY)
        draw.text((x + pad_x + 7, cur_y + 3), tag_text, fill=IVORY, font=tag_font)

        kicker_font = load_font(SANS_BOLD, 11)
        draw.text((x + pad_x + tag_w + 10, cur_y + 3), panel["kicker"], fill=BURGUNDY, font=kicker_font)
        cur_y += 26
    else:
        draw.rectangle([(x, y), (x + width, y + 2)], fill=accent)
        cur_y = y + 10
        kicker_font = load_font(SANS_BOLD, 11)
        draw.text((x + pad_x, cur_y), panel["kicker"], fill=accent, font=kicker_font)
        cur_y += 20

    headline_font = load_font(SERIF_BOLD, 21 if is_lead else 20)
    headline_lines = wrap_text(draw, panel["headline"], headline_font, inner_w)
    for line in headline_lines:
        draw.text((x + pad_x, cur_y), line, fill=NAVY, font=headline_font)
        cur_y += 26
    cur_y += 9

    body_font = load_font(SANS_REG, 14)
    body_lines = wrap_text(draw, panel["body"], body_font, inner_w)
    max_body_y = y + height - 10
    for line in body_lines:
        if cur_y + 20 > max_body_y:
            raise ValueError(f"Panel '{panel['kicker']}' overflowed vertical bounds")
        draw.text((x + pad_x, cur_y), line, fill=MUTED_NAVY, font=body_font)
        cur_y += 21


def draw_footers(draw: ImageDraw.ImageDraw, y_top: int) -> None:
    draw.line([(MARGIN_X, y_top), (CANVAS_SIZE - MARGIN_X, y_top)], fill=NAVY, width=2)
    cur_y = y_top + 10
    kicker_font = load_font(SANS_BOLD, 11)

    for idx, (kicker, summary, color) in enumerate(FOOTERS):
        badge_w = int(text_width(draw, kicker, kicker_font)) + 16
        draw.rectangle([(MARGIN_X, cur_y), (MARGIN_X + badge_w, cur_y + 22)], fill=color)
        draw.text((MARGIN_X + 8, cur_y + 4), kicker, fill=IVORY, font=kicker_font)

        avail_w = CANVAS_SIZE - MARGIN_X - (MARGIN_X + badge_w + 12)
        text_font = fit_single_line(draw, summary, SANS_REG, 13, 10, avail_w)
        draw.text((MARGIN_X + badge_w + 12, cur_y + 3), summary, fill=NAVY, font=text_font)
        cur_y += 28
        if idx == 0:
            draw.line([(MARGIN_X, cur_y), (CANVAS_SIZE - MARGIN_X, cur_y)], fill=RULE_COLOR, width=1)
            cur_y += 8


def render(output_path: Path) -> None:
    img = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), IVORY)
    draw = ImageDraw.Draw(img)

    y = draw_masthead(draw)
    y = draw_stats_bar(draw, y)

    footer_y = 924
    grid_bottom = footer_y - 16
    row_gap = 18
    row_height = (grid_bottom - y - 2 * row_gap) // 3  # ~230 px per row

    col_x = [MARGIN_X, MARGIN_X + COL_WIDTH + COL_GAP]
    gutter_x = MARGIN_X + COL_WIDTH + COL_GAP // 2
    draw.line([(gutter_x, y), (gutter_x, grid_bottom)], fill=RULE_COLOR, width=1)

    for idx, panel in enumerate(PANELS):
        row = idx // 2
        col = idx % 2
        px = col_x[col]
        py = y + row * (row_height + row_gap)
        draw_panel(draw, panel, px, py, COL_WIDTH, row_height)
        if col == 0 and row < 2:
            sep_y = py + row_height + row_gap // 2
            draw.line([(MARGIN_X, sep_y), (CANVAS_SIZE - MARGIN_X, sep_y)], fill=RULE_COLOR, width=1)

    draw_footers(draw, footer_y)
    img.save(output_path, format="PNG", optimize=True)


if __name__ == "__main__":
    render(Path(__file__).resolve().parent / "entry.png")
