"""Lays out the model renders from render.js as the paper's two figures.

    python3 compose.py <folder render.js wrote to> <the paper's figures folder>

model-tips.png: the seven tips on the common wing, one panel each, all cropped to the same box so their sizes compare.
model-assembled.png: the wing on its stand with the Sharklet fitted, cropped to the model.
"""
import io
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageChops, ImageDraw, ImageFont

renders, out = Path(sys.argv[1]), Path(sys.argv[2])
FONTS = Path(__file__).resolve().parents[4] / "dev" / "papers" / "fonts"
CREAM, NAVY, INK, RULE = "#FBF8F0", "#141B26", "#1E2633", "#D9CBA6"


def font(name, size):
    f = TTFont(FONTS / name)          # the repository keeps Gelasio as WOFF2; Pillow needs plain TrueType
    f.flavor = None
    buf = io.BytesIO()
    f.save(buf)
    buf.seek(0)
    return ImageFont.truetype(buf, size)


def content_box(im, margin):
    diff = ImageChops.difference(im, Image.new("RGB", im.size, CREAM)).convert("L").point(lambda v: 255 if v > 6 else 0)
    x0, y0, x1, y1 = diff.getbbox()
    return max(0, x0 - margin), max(0, y0 - margin), min(im.width, x1 + margin), min(im.height, y1 + margin)


TIPS = [("Tip1_Plain", "Plain tip (no device)"), ("Tip2_WingtipFence_A320ceo", "Wingtip fence, A320ceo"),
        ("Tip3_BlendedWinglet_737", "Blended winglet, 737NG"), ("Tip4_Sharklet_A320", "Sharklet, A320"),
        ("Tip5_RakedWingtip_777", "Raked wingtip, 777"), ("Tip6_SplitScimitar_737", "Split Scimitar, 737NG"),
        ("Tip7_Winglet_A350", "Winglet, A350")]

ims = [Image.open(renders / f"tip-{t}.png").convert("RGB") for t, _ in TIPS]
boxes = [content_box(im, 24) for im in ims]
box = (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))
cw, ch = box[2] - box[0], box[3] - box[1]
cols, pad, head = 4, 24, 72
sheet = Image.new("RGB", (cols * cw + (cols + 1) * pad, 2 * (ch + head) + 3 * pad), CREAM)
d = ImageDraw.Draw(sheet)
bold, regular = font("gelasio-latin-600-normal.woff2", 34), font("gelasio-latin-400-normal.woff2", 30)
for i, (im, (_, label)) in enumerate(zip(ims, TIPS)):
    x, y = pad + (i % cols) * (cw + pad), pad + (i // cols) * (ch + head + pad)
    sheet.paste(im.crop(box), (x, y + head))
    d.rectangle([x, y, x + cw - 1, y + ch + head - 1], outline=RULE, width=2)
    d.ellipse([x + 18, y + 16, x + 58, y + 56], fill=NAVY)
    d.text((x + 38, y + 37), str(i + 1), fill=CREAM, font=bold, anchor="mm")
    d.text((x + 72, y + 37), label, fill=INK, font=regular, anchor="lm")
x, y = pad + 3 * (cw + pad), pad + ch + head + pad
for k, line in enumerate(["Grey: the common wing section", "Brass: the swappable tip", "Same camera and scale", "for every tip, 1:35"]):
    d.text((x + 24, y + ch // 2 - 30 + k * 46), line, fill=INK, font=regular)
sheet.save(out / "model-tips.png", optimize=True)

a = Image.open(renders / "assembled.png").convert("RGB")
a.crop(content_box(a, 80)).save(out / "model-assembled.png", optimize=True)
print("figures written:", sheet.size, Image.open(out / "model-assembled.png").size)
