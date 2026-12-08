#!/usr/bin/env python3
"""Compose the host-preview renders into a contact sheet.

Usage:  python3 tools/make_contact_sheet.py [landscape|portrait|all] [output.png]
Needs:  Pillow (pip install pillow). Run `sh tools/host_preview/build_preview.sh` first.
Default (all): preview/CONTACT_SHEET_V4_3.png and preview/CONTACT_SHEET_V4_3_PORTRAIT.png
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "host_preview", "out")
PREVIEW_DIR = os.path.join(HERE, "..", "preview")

# (file in host_preview/out without .png, caption)
LANDSCAPE = [
    ("00_splash", "00 STARTUP SPLASH"), ("01_now", "01 NOW"), ("01b_now_night", "01b NOW - NIGHT"),
    ("02_24h", "02 24H TEMP"), ("03_7day", "03 7-DAY"), ("04_sun", "04 SUN"),
    ("05_time", "05 TIME"), ("06c_radar_tab", "06c RADAR TAB"), ("07_settings", "07 SETTINGS"),
    ("01d_now_storm", "01d NOW - STORM"), ("06_radar_info_nocard", "06 RADAR TAB - no SD card"), ("04b_sun_night", "04b SUN - NIGHT"),
    ("13_ac_cool", "13 AC - COOL"), ("13d_ac_heat", "13d AC - HEAT"), ("06b_radar_info_downloading", "06b RADAR - downloading"),
    ("08_wifi_scan", "08 WI-FI SCAN"), ("09_wifi_list", "09 WI-FI LIST"), ("11_keyboard", "11 KEYBOARD"),
    ("10_location", "10 LOCATION"), ("12_mouse", "12 MOUSE WIGGLER"), ("32_calibration", "32 TOUCH CALIBRATION"),
]
PORTRAIT = [
    ("20_p_now", "P NOW"), ("21_p_24h", "P 24H"), ("22_p_7day", "P 7-DAY"), ("23_p_sun", "P SUN"),
    ("24_p_time", "P TIME"), ("25_p_settings", "P SETTINGS"), ("26_p_keyboard", "P KEYBOARD"), ("27_p_ac", "P AC"),
]
SHEETS = {  # name -> (tiles, columns, output file)
    "landscape": (LANDSCAPE, 3, "CONTACT_SHEET_V4_3.png"),
    "portrait": (PORTRAIT, len(PORTRAIT), "CONTACT_SHEET_V4_3_PORTRAIT.png"),
}
MARGIN, LABEL_H, BG, FG = 6, 26, (5, 10, 18), (190, 205, 220)
FONTS = ["/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf",
         "C:/Windows/Fonts/arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def load_font(size=12):
    for p in FONTS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build(tiles, cols, out):
    imgs = []
    for name, caption in tiles:
        path = os.path.join(OUT_DIR, name + ".png")
        if not os.path.exists(path):
            sys.exit(f"missing {path} - run tools/host_preview/build_preview.sh first")
        imgs.append((Image.open(path).convert("RGB"), caption))
    w, h = imgs[0][0].size
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols + 1) * MARGIN, rows * (h + LABEL_H) + MARGIN), BG)
    d, font = ImageDraw.Draw(sheet), load_font()
    for i, (im, caption) in enumerate(imgs):
        x = MARGIN + (i % cols) * (w + MARGIN)
        y = MARGIN + (i // cols) * (h + LABEL_H)
        sheet.paste(im, (x, y))
        d.text((x + 4, y + h + 6), caption, font=font, fill=FG)
    sheet.save(out)
    print(out, sheet.size)


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which not in SHEETS and which != "all":
        sys.exit("usage: make_contact_sheet.py [landscape|portrait|all] [output.png]")
    names = list(SHEETS) if which == "all" else [which]
    for n in names:
        tiles, cols, fname = SHEETS[n]
        out = sys.argv[2] if len(sys.argv) > 2 and which != "all" else os.path.join(PREVIEW_DIR, fname)
        build(tiles, cols, out)


if __name__ == "__main__":
    main()
