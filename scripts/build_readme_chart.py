"""Render a high-DPI PNG of the hospital charity-care scatter chart for README.md.

Reads ``web/data/charity_care_gap_index_2022.json`` and draws the same log-log
comparison shown on ``/hospitals/`` (IRS Schedule H line 7a vs CMS Worksheet
S-10 line 23 for the 493 ranked single-facility hospitals), saved as a clean
light-surface PNG that renders clearly in GitHub's light and dark themes.

Usage: ``uv run python scripts/build_readme_chart.py``
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

INDEX_JSON = Path("web/data/charity_care_gap_index_2022.json")
OUT_PNG = Path("artifacts/charity_care_gap_chart.png")

MENLO = "/System/Library/Fonts/Menlo.ttc"
SFMONO = "/System/Library/Fonts/SFNSMono.ttf"

W, H = 1440, 1000
BG = (252, 252, 252)
FG = (20, 20, 20)
MUTED = (95, 95, 95)
GRID = (224, 224, 224)
PARITY = (110, 110, 110)
HALF = (180, 180, 180)
POS = (160, 68, 19)  # CMS > IRS (matches MARK_POS_LIGHT)
NEG = (31, 87, 147)  # IRS > CMS (matches MARK_NEG_LIGHT)
EQ = (120, 120, 120)

PL, PR, PT, PB = 150, 70, 130, 130
PW, PH = W - PL - PR, H - PT - PB
LO, HI = math.log10(8e5), math.log10(1.6e8)


def _font(path: str, size: int, idx: int = 0) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(path, size, index=idx)
    except OSError:
        return ImageFont.load_default()


def _x(val: float) -> float:
    return PL + (math.log10(val) - LO) / (HI - LO) * PW


def _y(val: float) -> float:
    return PT + PH - (math.log10(val) - LO) / (HI - LO) * PH


def render() -> Image.Image:
    data = json.loads(INDEX_JSON.read_text())
    rows = data["rows"]
    tax_year = data["tax_year"]
    cms_larger = sum(1 for r in rows if r["gap"] > 0)
    irs_larger = sum(1 for r in rows if r["gap"] < 0)
    over50 = data["counts"]["clean_aligned_over_50pct"]

    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    title_f = _font(MENLO, 26, idx=1)
    sub_f = _font(SFMONO, 17)
    tick_f = _font(SFMONO, 17)
    axis_f = _font(MENLO, 18, idx=1)
    lbl_f = _font(SFMONO, 15)

    draw.text(
        (PL, 32),
        f"Hospital charity care: CMS Worksheet S-10 vs IRS Schedule H (TY{tax_year})",
        font=title_f,
        fill=FG,
    )
    draw.text(
        (PL, 68),
        f"{len(rows)} single-facility nonprofit hospitals, same fiscal period, log scale · "
        f"{over50} differ by >50% of the larger figure",
        font=sub_f,
        fill=MUTED,
    )

    # Grid & ticks
    ticks = [
        (1e6, "$1M"),
        (2e6, "$2M"),
        (5e6, "$5M"),
        (1e7, "$10M"),
        (2e7, "$20M"),
        (5e7, "$50M"),
        (1e8, "$100M"),
    ]
    for v, label in ticks:
        px, py = _x(v), _y(v)
        draw.line([(px, PT), (px, PT + PH)], fill=GRID, width=1)
        draw.line([(PL, py), (PL + PW, py)], fill=GRID, width=1)
        bbox = draw.textbbox((0, 0), label, font=tick_f)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((px - tw / 2, PT + PH + 14), label, font=tick_f, fill=MUTED)
        draw.text((PL - tw - 16, py - th / 2), label, font=tick_f, fill=MUTED)

    # Frame
    draw.rectangle([PL, PT, PL + PW, PT + PH], outline=GRID, width=2)

    # Parity line (y = x) and 2x guide lines (y = 2x, y = x/2)
    draw.line([(_x(8e5), _y(8e5)), (_x(1.6e8), _y(1.6e8))], fill=PARITY, width=2)
    draw.line([(_x(8e5), _y(1.6e6)), (_x(8e7), _y(1.6e8))], fill=HALF, width=1)
    draw.line([(_x(1.6e6), _y(8e5)), (_x(1.6e8), _y(8e7))], fill=HALF, width=1)

    # Dots (smallest gap first so top outliers sit on top)
    ordered = sorted(rows, key=lambda r: abs(r["gap"]))
    for r in ordered:
        px, py = _x(r["irs_7a"]), _y(r["cms_s10"])
        color = POS if r["gap"] > 0 else NEG if r["gap"] < 0 else EQ
        rad = 5.5
        draw.ellipse([px - rad, py - rad, px + rad, py + rad], fill=color, outline=BG, width=1)

    # Ring & label top 5 by dollar difference
    label_offsets = [
        (10, 18, "right"),  # Yale New Haven (below its dot, wide open space)
        (14, -10, "left"),  # Tampa General (right of dot)
        (-16, -26, "right"),  # Long Island Jewish (above-left of dot)
        (14, -10, "left"),  # St. Peter's (right of dot)
        (-16, -24, "right"),  # St. Joseph's (above-left of dot)
    ]
    for i, r in enumerate(rows[:5]):
        px, py = _x(r["irs_7a"]), _y(r["cms_s10"])
        draw.ellipse([px - 9, py - 9, px + 9, py + 9], outline=FG, width=2)
        dx, dy, align = label_offsets[i]
        text = r["name"]
        bbox = draw.textbbox((0, 0), text, font=lbl_f)
        tw = bbox[2] - bbox[0]
        tx = px + dx - (tw if align == "right" else 0)
        ty = py + dy
        draw.rectangle([tx - 4, ty - 2, tx + tw + 4, ty + 20], fill=BG)
        draw.text((tx, ty), text, font=lbl_f, fill=FG)

    # Legend box (top-left of plot area)
    lx, ly = PL + 22, PT + 18
    draw.rectangle([lx - 10, ly - 10, lx + 470, ly + 102], fill=BG, outline=GRID, width=1)
    draw.ellipse([lx, ly + 4, lx + 12, ly + 16], fill=POS)
    draw.text(
        (lx + 22, ly),
        f"Above diagonal: larger on CMS S-10 ({cms_larger})",
        font=lbl_f,
        fill=FG,
    )
    draw.ellipse([lx, ly + 32, lx + 12, ly + 44], fill=NEG)
    draw.text(
        (lx + 22, ly + 28),
        f"Below diagonal: larger on IRS Schedule H ({irs_larger})",
        font=lbl_f,
        fill=FG,
    )
    draw.line([(lx, ly + 66), (lx + 14, ly + 66)], fill=PARITY, width=2)
    draw.text(
        (lx + 22, ly + 56),
        "Diagonal: equal · outer lines: 2x difference",
        font=lbl_f,
        fill=MUTED,
    )

    # Axis titles
    x_title = "IRS Form 990 Schedule H line 7a (e), net financial assistance at cost"
    xb = draw.textbbox((0, 0), x_title, font=axis_f)
    draw.text((PL + (PW - (xb[2] - xb[0])) / 2, H - 72), x_title, font=axis_f, fill=FG)

    y_title = "CMS Worksheet S-10 line 23, cost of charity care"
    yb = draw.textbbox((0, 0), y_title, font=axis_f)
    yt_img = Image.new("RGBA", (yb[2] - yb[0] + 20, yb[3] - yb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(yt_img).text((10, 10), y_title, font=axis_f, fill=FG)
    rot = yt_img.rotate(90, expand=True)
    img.paste(rot, (26, int(PT + (PH - rot.height) / 2)), rot)

    draw.text(
        (PL, H - 34),
        "Sources: CMS HCRIS (FY2022–FY2023) & IRS Form 990 Schedule H (TY2022) · troveproject.com/hospitals/",
        font=lbl_f,
        fill=MUTED,
    )
    return img


def main() -> None:
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img = render()
    img.save(OUT_PNG, optimize=True)
    print(f"  → wrote {OUT_PNG} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
