# -*- coding: utf-8 -*-
"""把 33 格排成 7 页"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build3 import PANELS

SRC = r"C:\Users\Lonely\AppData\Local\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI\output"
DST = r"C:\Users\Lonely\Desktop\ComfyUI-中国历史与原神\测试出图\雨夜的客人_v3"
os.makedirs(DST, exist_ok=True)

PAGE_W, MARGIN, GUTTER = 1240, 16, 9
BG = (250, 248, 244)
BORDER = (30, 26, 24)
NO_HEAD = "。，、；：？！）》」』…—"

try:
    F_DIA = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 24)
    F_PG = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 15)
except Exception:
    F_DIA = F_PG = ImageFont.load_default()


def fit(im, bw, bh):
    w, h = im.size
    s = max(bw / w, bh / h)
    im = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
    nw, nh = im.size
    l, t = (nw - bw) // 2, (nh - bh) // 2
    return im.crop((l, t, l + bw, t + bh))


def wrap(text, font, mw):
    lines, cur = [], ""
    for ch in text:
        if font.getlength(cur + ch) > mw and cur:
            if ch in NO_HEAD:
                lines.append(cur + ch); cur = ""
            else:
                lines.append(cur); cur = ch
        else:
            cur += ch
    if cur: lines.append(cur)
    return lines


def bubble(d, xy, text, kind="dialog", mw=280):
    font = F_DIA
    lines = wrap(text, font, mw)
    px, py, lh = 14, 10, 30
    w = int(max(font.getlength(l) for l in lines) + px * 2)
    h = int(len(lines) * lh + py * 2)
    x, y = xy
    box = [x, y, x + w, y + h]
    if kind == "dialog":
        d.rounded_rectangle(box, radius=14, fill=(255, 255, 253), outline=BORDER, width=3)
    else:
        d.rectangle(box, fill=(255, 252, 240), outline=BORDER, width=3)
    ty = y + py
    for l in lines:
        d.text((x + px, ty), l, font=font, fill=(26, 24, 22))
        ty += lh


def layouts(n):
    if n == 4:
        hw = (PAGE_W - MARGIN * 2 - GUTTER) // 2
        return [(MARGIN, MARGIN, PAGE_W - MARGIN * 2, 400),
                (MARGIN, MARGIN + 400 + GUTTER, hw, 480),
                (MARGIN + hw + GUTTER, MARGIN + 400 + GUTTER, hw, 480),
                (MARGIN, MARGIN + 400 + 480 + GUTTER * 2, PAGE_W - MARGIN * 2, 460)]
    if n == 5:
        hw = (PAGE_W - MARGIN * 2 - GUTTER) // 2
        h1, h2, h3 = 330, 430, 430
        y2 = MARGIN + h1 + GUTTER
        y3 = y2 + h2 + GUTTER
        return [(MARGIN, MARGIN, PAGE_W - MARGIN * 2, h1),
                (MARGIN, y2, hw, h2), (MARGIN + hw + GUTTER, y2, hw, h2),
                (MARGIN, y3, hw, h3), (MARGIN + hw + GUTTER, y3, hw, h3)]
    if n == 3:
        h = 470
        return [(MARGIN, MARGIN + i * (h + GUTTER), PAGE_W - MARGIN * 2, h) for i in range(3)]
    return []


def build_page(pno, idx):
    keys = sorted([k for k in PANELS if PANELS[k]["page"] == pno])
    cells = layouts(len(keys))
    if not cells:
        return None
    total = max(y + h for (x, y, w, h) in cells) + MARGIN + 24
    cv = Image.new("RGB", (PAGE_W, total), BG)
    d = ImageDraw.Draw(cv)
    for key, (x, y, w, h) in zip(keys, cells):
        p = os.path.join(SRC, f"V3_{key.replace('-', '_')}_00001_.png")
        if not os.path.exists(p):
            print(f"  [MISS] {key}"); continue
        cv.paste(fit(Image.open(p).convert("RGB"), w, h), (x, y))
        d.rectangle([x, y, x + w, y + h], outline=BORDER, width=4)
        sp = PANELS[key]
        if sp.get("speech"):
            bubble(d, (x + 16, y + 14), sp["speech"], sp.get("stype", "dialog"))
    d.text((PAGE_W - 60, total - 22), f"- {idx} -", font=F_PG, fill=(148, 144, 138))
    out = os.path.join(DST, f"page_{idx:02d}.png")
    cv.save(out, "PNG")
    print(f"[ok] P{idx} {len(keys)}格 {cv.size}")
    return cv


if __name__ == "__main__":
    pages = []
    for i, pno in enumerate(sorted({PANELS[k]["page"] for k in PANELS}), 1):
        c = build_page(pno, i)
        if c: pages.append(c)
    if pages:
        pdf = os.path.join(DST, "雨夜的客人.pdf")
        pages[0].save(pdf, "PDF", resolution=150.0, save_all=True, append_images=pages[1:])
        print(f"\n[ok] PDF {pdf}  {os.path.getsize(pdf)/1048576:.2f} MB  {len(pages)} 页")
