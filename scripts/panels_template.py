# -*- coding: utf-8 -*-
"""
分格规格模板 —— 复制这个文件改成你的故事

核心约定：
  一格一图，每格独立标 尺寸/类型/景别/表情/台词
  镜头用代号，由 SHOT 表转英文（不要直接写 close-up，会被无视）
"""

PANELS = {}

def P(key, page, size, kind, act, shot="ms", face=None,
      speech=None, stype="dialog", crop=None):
    """注册一格。
    kind: scene | char | two | detail
    crop: shoulder | bust | waist | knee | full
    """
    PANELS[key] = dict(page=page, size=size, kind=kind, act=act,
                       shot=shot, face=face, speech=speech,
                       stype=stype, crop=crop)


# ============ 示例（照这个格式写你的） ============
P("01-1", "01", (1024, 576), "scene",
  "An empty street at dawn, paper lanterns still hanging, thin mist between the tiled roofs",
  shot="els")

P("01-2", "01", (1024, 700), "char",
  "She pushes the gate open and steps out, holding a long bamboo broom",
  shot="ls", crop="full")

P("01-3", "01", (1024, 700), "char",
  "She looks up at the sky, one hand on her hat brim",
  shot="cu", face="smile_real", speech="还早。")

P("01-4", "01", (1024, 576), "detail",
  "A single plum blossom petal resting on a wooden step, extremely close",
  shot="detail")

# ============ 表情库（直接抄） ============
FACE = {
    "smile_work": "a polite professional smile, her lips closed and the corners lifted, "
                  "her eyes curved into soft arcs, a pale even complexion",
    "smile_real": "a genuine warm smile, fine crinkles at the outer corners of both eyes, "
                  "her lips slightly parted with her upper teeth showing, "
                  "a soft pink blush high on both cheeks",
    "shy":        "a shy flustered look, her eyes glancing down and away with her lashes lowered, "
                  "her brows drawn up in the middle into a small worried arch, "
                  "a deep pink blush across both cheeks, a small sweat drop at her temple",
    "serious":    "a serious focused look, her eyes wide and fixed ahead, "
                  "her brows pulled down toward the centre, her lips pressed into a firm line",
    "tired":      "a tired look, her eyes half-lidded with soft shadows beneath them, "
                  "her brows relaxed, her lips softly parted, her skin pale and matte",
    "surprise":   "a startled look, her eyes round and wide with white all around the iris, "
                  "her brows shot up high, her lips open in a small round O",
    "laugh":      "laughing out loud, her head tipped back, both eyes closed into upward curves, "
                  "her mouth wide open, a wide blush across her nose and cheeks",
    "sleep":      "her eyes fully closed with her lashes against her cheeks, "
                  "every muscle relaxed, her lips slightly parted",
}

# ============ 镜头库（直接抄） ============
SHOT = {
    "els":  "Extreme long shot, the landscape filling almost the whole frame and the figures tiny in the lower third",
    "ls":   "Long shot, both figures full body from head to feet with the room visible around them",
    "ms":   "Medium shot, framed from the waist up, the subject filling the middle of the frame",
    "ms2":  "Two-shot medium, both of them framed from the waist up facing each other",
    "cu":   "A close-up portrait, her head and shoulders filling the entire frame, cropped at the top of her shoulders",
    "ecu":  "An extreme tight close-up of her face, her head filling the full height of the frame",
    "detail": "An extreme close-up where a single patch of skin and cloth fills the whole frame",
    "low":  "Low angle looking up at her, the dark ceiling boards behind her head",
    "high": "High angle looking down at her, the surface spread out below her body",
    "ots":  "Over-the-shoulder shot from behind him, her face centred in the frame",
    "back": "View from directly behind her, her back and shoulders filling the frame",
    "side": "Wide side profile angle with both of their bodies in full view",
}

if __name__ == "__main__":
    from collections import Counter
    n = len(PANELS)
    pages = {}
    for k, v in PANELS.items():
        pages.setdefault(v["page"], []).append(k)
    silent = sum(1 for v in PANELS.values() if not v["speech"])
    print(f"总格数 {n} / {len(pages)} 页 / 无对白 {silent} ({silent/n*100:.1f}%)")
    for p in sorted(pages):
        print(f"  P{p}: {len(pages[p])} 格")
    print("镜头分布:", dict(Counter(v["shot"] for v in PANELS.values())))
    print("表情分布:", dict(Counter(v["face"] for v in PANELS.values() if v["face"])))

