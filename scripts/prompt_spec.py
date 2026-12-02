# -*- coding: utf-8 -*-
"""
prompt 组装器 v2 —— 加入完整的镜头语言

依据：
  shuohao-skills/novel-storyboard/references/shot-writing.md
    "构图要量化，不能只写景别"
    五个字段：lens（焦距+景深）/ cameraPosition（机位）/ composition（构图）
              / eyeline（视线落点）/ focus（焦点）
  adult.md「Prompt architecture for explicit scenes」的块顺序
  SKILL.md「Every prompt」

★ 镜头变化的核心是「焦距 + 景深」的组合，不是换景别词：
    强化人物、虚化背景  → 85mm 长焦 + 极浅景深
    强化背景、交代环境  → 24mm 广角 + 深景深
    聚焦回人物细节      → 100mm macro + 极浅景深
"""

MEDIUM = "A two-dimensional anime illustration"

BODY_HU = (
    "the woman from Picture 1, Hu Tao, a slim young woman with very long dark brown hair "
    "in two low twin tails with reddish tips, red plum-blossom eyes, "
    "a black wide-brimmed hat with a red plum blossom ornament, pale porcelain white skin, "
    "a narrow waist and curved hips"
)
BODY_HU_NUDE = (
    "the woman from Picture 1, Hu Tao, a slim young woman with very long dark brown hair "
    "in two low twin tails, red plum-blossom eyes, pale porcelain white skin, "
    "full round breasts with pale pink nipples, a narrow waist, curved hips, a shaved smooth vulva"
)
BODY_MAN = (
    "a lean young man with short braided blonde hair, a flat muscular chest, narrow hips, an erect penis"
)

LIGHT = "Soft overcast daylight with neutral white balance and faint cool shadows"
DAWN = "Pale cold dawn light through the lattice window with a soft grey-gold tone"
STYLE_TAIL = ("Clean cel-shaded colour, crisp contour lines, matte paper texture. "
              "A single clean full-bleed frame")

# ===== 场景 =====
BG_STREET = (
    "A narrow stone-paved street in Liyue Harbor at night in heavy rain: tiled roofs with upturned "
    "eaves on both sides, red paper lanterns hanging under the eaves, wet flagstones reflecting the "
    "warm light, distant mountains behind the rooftops"
)
BG_DOOR = (
    "The doorway of the Wangsheng Funeral Parlor in Liyue: a tall carved wooden door standing open, "
    "a red lacquered pillar beside it, a paper lantern above the lintel, rain falling on the wet step"
)
BG_ROOM = (
    "A reception room in a traditional Liyue mansion: dark polished wooden floorboards, carved wooden "
    "lattice windows, tall red lacquered pillars, a folding screen painted with an ink landscape, "
    "a low rosewood table with a celadon tea set, a bronze incense burner, paper lanterns on the beams"
)
BG_MATTRESS = (
    "A reception room in a traditional Liyue mansion at night: dark polished wooden floorboards, "
    "carved wooden lattice windows, red lacquered pillars, a folding screen painted with an ink "
    "landscape behind, paper lanterns casting warm light, a thick padded mattress with a pale silk quilt"
)
BG_DAWN = (
    "The same reception room at dawn: dark polished wooden floorboards, carved wooden lattice windows, "
    "red lacquered pillars, a folding screen, a cold brazier, a thick padded mattress with a silk quilt"
)

# ===== 镜头预设：焦距 + 景深（这是镜头变化的总开关）=====
LENS = {
    # 广角深景深：交代环境，人物退后
    "wide_deep": "24mm wide angle lens with deep focus, every surface from front to back equally sharp",
    "wide_mid": "28mm wide angle lens with medium depth of field, the room readable behind her",
    # 标准：人物与环境平衡
    "std": "50mm lens with medium depth of field",
    # 长焦浅景深：强化人物，背景融成光斑
    "tele_bokeh": "85mm short telephoto lens with very shallow depth of field, the room melting into soft warm bokeh behind her",
    "tele_sharp": "85mm short telephoto lens with shallow depth of field, sharp on her and softly blurred behind",
    # 微距：只剩局部
    "macro": "100mm macro lens with extremely shallow depth of field, only a small area in focus",
}


def _join(blocks):
    return ". ".join(b.rstrip(".").strip() for b in blocks if b) + "."


def camera_block(lens, position=None, composition=None, eyeline=None, focus=None):
    """镜头块：焦距景深 + 机位 + 构图 + 视线 + 焦点"""
    parts = [LENS.get(lens, lens)]
    if position:
        parts.append(f"Camera {position}")
    if composition:
        parts.append(composition)
    if eyeline:
        parts.append(eyeline)
    if focus:
        parts.append(focus)
    return ". ".join(p.rstrip(".") for p in parts)


def explicit(act, cam, env, mood, body_f=None, body_m=None, arousal="", light=LIGHT):
    blocks = [MEDIUM]
    if body_f:
        blocks.append(f"The woman is {body_f}")
    if body_m:
        blocks.append(f"The man is {body_m}")
    blocks.append(act)
    if arousal:
        blocks.append(arousal)
    blocks.append(cam)
    blocks.append(env)
    blocks.append(light)
    blocks.append(mood)
    blocks.append(STYLE_TAIL)
    return _join(blocks)


def solo(body, act, cam, env, mood, arousal="", light=LIGHT):
    blocks = [MEDIUM, f"The woman is {body}", act]
    if arousal:
        blocks.append(arousal)
    blocks += [cam, env, light, mood, STYLE_TAIL]
    return _join(blocks)


def scene(desc, cam, env, mood, light=LIGHT):
    return _join([MEDIUM, desc, cam, env, light, mood, STYLE_TAIL])


if __name__ == "__main__":
    # 演示三种镜头变化
    print("=== ① 远景：交代地点，广角深景深 ===")
    print(scene("The rain-soaked street stretches away, empty and dark",
                camera_block("wide_deep", "high on the opposite rooftop looking down the street",
                             "Centred composition with the street receding to a vanishing point",
                             None, "Focus deep, the far lanterns as sharp as the near stones"),
                BG_STREET, "Cold, wet, empty"))
    print()
    print("=== ② 远景但不换地点：长焦压缩 + 背景虚化，强化人物 ===")
    print(solo(BODY_HU_NUDE, "She kneels upright on the mattress, her arms loose at her sides",
               camera_block("tele_bokeh", "at mattress level directly in front of her",
                            "Centred composition, her body filling the middle third",
                            "Her eyeline lowered toward the mattress",
                            "Focus on her eyes, the room behind melting into warm bokeh"),
               BG_MATTRESS, "Intimate, warm"))
    print()
    print("=== ③ 聚焦回人物：微距，只剩局部 ===")
    print(solo(BODY_HU_NUDE, "Extreme close-up where his shaft enters her",
               camera_block("macro", "at mattress level, low side angle",
                            "Diagonal composition along her thigh",
                            None, "Focus locked on the point where their bodies meet"),
               BG_MATTRESS, "Tense, close"))

