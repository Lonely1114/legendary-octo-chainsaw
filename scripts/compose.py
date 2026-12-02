# -*- coding: utf-8 -*-
"""
分格漫画排版器
把逐格生成的图排成页面：白框 + 气泡 + 旁白 + PDF

依赖：Pillow
"""
import os
from PIL import Image, ImageDraw, ImageFont

PAGE_W, MARGIN, GUTTER = 1240, 16, 9
BG = (250, 248, 244)
BORDER = (30, 26, 24)

# 中文禁则：这些字符不能出现在行首
NO_HEAD = "。，、；：？！）》」』…—"

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
]


def _font(size):
    for p in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


def fit(im, bw, bh):
    """等比缩放并居中裁切，填满目标框。"""
    w, h = im.size
    s = max(bw / w, bh / h)
    im = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
    nw, nh = im.size
    l, t = (nw - bw) // 2, (nh - bh) // 2
    return im.crop((l, t, l + bw, t + bh))


def wrap(text, font, mw):
    """按宽度折行，处理中文禁则。"""
    lines, cur = [], ""
    for ch in text:
        if font.getlength(cur + ch) > mw and cur:
            if ch in NO_HEAD:
                lines.append(cur + ch)
                cur = ""
            else:
                lines.append(cur)
                cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def bubble(d, xy, text, kind="dialog", mw=290, size=24):
    """画气泡或旁白框。dialog=圆角框，narr=方框。"""
    font = _font(size if kind == "dialog" else size - 2)
    lines = wrap(text, font, mw)
    px, py, lh = 14, 10, 31
    w = int(max(font.getlength(l) for l in lines) + px * 2)
    h = int(len(lines) * lh + py * 2)
    x, y = xy
    box = [x, y, x + w, y + h]
    if kind == "dialog":
        d.rounded_rectangle(box, radius=15, fill=(255, 255, 253),
                            outline=BORDER, width=3)
    else:
        d.rectangle(box, fill=(255, 252, 240), outline=BORDER, width=3)
    ty = y + py
    for l in lines:
        d.text((x + px, ty), l, font=font, fill=(26, 24, 22))
        ty += lh


def layouts(n):
    """按格数返回 [(x, y, w, h)]。不要全片套同一个模板。"""
    if n == 3:
        h = 470
        return [(MARGIN, MARGIN + i * (h + GUTTER), PAGE_W - MARGIN * 2, h)
                for i in range(3)]
    if n == 4:
        hw = (PAGE_W - MARGIN * 2 - GUTTER) // 2
        h1, h2, h3 = 400, 470, 470
        return [
            (MARGIN, MARGIN, PAGE_W - MARGIN * 2, h1),
            (MARGIN, MARGIN + h1 + GUTTER, hw, h2),
            (MARGIN + hw + GUTTER, MARGIN + h1 + GUTTER, hw, h2),
            (MARGIN, MARGIN + h1 + h2 + GUTTER * 2, PAGE_W - MARGIN * 2, h3),
        ]
    if n == 5:
        hw = (PAGE_W - MARGIN * 2 - GUTTER) // 2
        h1, h2, h3 = 330, 420, 420
        y2 = MARGIN + h1 + GUTTER
        y3 = y2 + h2 + GUTTER
        return [
            (MARGIN, MARGIN, PAGE_W - MARGIN * 2, h1),
            (MARGIN, y2, hw, h2),
            (MARGIN + hw + GUTTER, y2, hw, h2),
            (MARGIN, y3, hw, h3),
            (MARGIN + hw + GUTTER, y3, hw, h3),
        ]
    return []


def build_page(panels, out_path, page_no=""):
    """
    panels: [{"img": path, "speech": str|None, "stype": "dialog"|"narr"}]
    """
    cells = layouts(len(panels))
    if not cells:
        raise ValueError(f"不支持 {len(panels)} 格")
    total = max(y + h for (x, y, w, h) in cells) + MARGIN + 24
    cv = Image.new("RGB", (PAGE_W, total), BG)
    d = ImageDraw.Draw(cv)

    for p, (x, y, w, h) in zip(panels, cells):
        if not os.path.exists(p["img"]):
            print(f"  [MISS] {p['img']}")
            continue
        cv.paste(fit(Image.open(p["img"]).convert("RGB"), w, h), (x, y))
        d.rectangle([x, y, x + w, y + h], outline=BORDER, width=4)
        if p.get("speech"):
            bubble(d, (x + 16, y + 14), p["speech"], p.get("stype", "dialog"))

    if page_no:
        f = _font(15)
        d.text((PAGE_W - 64, total - 22), f"- {page_no} -", font=f, fill=(148, 144, 138))
    cv.save(out_path, "PNG")
    return cv


def to_pdf(pages, pdf_path):
    if not pages:
        return
    pages[0].save(pdf_path, "PDF", resolution=150.0,
                  save_all=True, append_images=pages[1:])
    print(f"[ok] {pdf_path} {os.path.getsize(pdf_path)/1048576:.2f} MB {len(pages)} 页")


if __name__ == "__main__":
    print("这是一个库，import 使用：")
    print("  from compose import build_page, to_pdf")
    print("  pages = [build_page(panels_per_page, f'page_{i}.png', i) for ...]")
    print("  to_pdf(pages, 'book.pdf')")
