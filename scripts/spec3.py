# -*- coding: utf-8 -*-
"""
《雨夜的客人》—— 33 格完整规格（含镜头节奏）

每格七项：尺寸 / 参考图 / 背景 / 动作 / 镜头(lens+机位+构图+视线+焦点) / 台词 / 情绪

镜头变化原则（用户要求 + shot-writing.md 规范）：
  换地点  → 广角深景深（wide_deep），环境清楚，人物很小或无
  强化人物 → 长焦浅景深（tele_bokeh），背景融成光斑
  聚焦细节 → 微距（macro），只剩一个局部
  人物与关系 → 标准或中广角（std / wide_mid），两者都在画面

节奏：远景 → 中景 → 近景 → 特写 → 微距，换地点回远景
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prompt_spec import (BODY_HU, BODY_HU_NUDE, BODY_MAN, LIGHT, DAWN,
                         BG_STREET, BG_DOOR, BG_ROOM, BG_MATTRESS, BG_DAWN,
                         camera_block)

R_D, R_N, R_F = "ht_ref.png", "ht_nude.png", "ht_face.png"

PANELS = {}


def P(key, page, size, ref, env, light, body_f, body_m, act, arousal, cam, mood, speech=None, stype="dialog"):
    PANELS[key] = dict(page=page, size=size, ref=ref, env=env, light=light,
                       body_f=body_f, body_m=body_m, act=act, arousal=arousal,
                       cam=cam, mood=mood, speech=speech, stype=stype)


# ============ 一 · 相遇（雨夜）============
P("01-1","01",(1024,576),R_D,BG_STREET,LIGHT,None,None,
  "The street stretches away into the rain, empty and dark",
  "",
  camera_block("wide_deep","high on the opposite rooftop looking down the empty street",
               "Centred composition with the street receding to a vanishing point",
               None,"Focus deep, the far lanterns as sharp as the near stones"),
  "Cold, wet, desolate")
P("01-2","01",(768,1024),R_D,BG_DOOR,LIGHT,BODY_HU,None,
  "She stands in the doorway holding a lantern up, looking out at the rain, warm light spilling onto the wet step",
  "",
  camera_block("std","at the foot of the step looking up at her",
               "Centred composition, her figure filling the doorway",
               "Her eyeline out past the camera into the rain",
               "Focus on her, the rain behind softly blurred"),
  "Warm against the cold night", "……这种天还有客人？")
P("01-3","01",(1024,1024),R_F,BG_DOOR,LIGHT,BODY_HU,None,
  "Close on her face lit from below by the lantern she holds, her eyes narrowed against the rain, "
  "dark strands stuck to her cheek",
  "",
  camera_block("tele_sharp","at her face level, a little below her chin",
               "Centred composition, her face filling the frame",
               "Her eyeline down toward the street below",
               "Focus on her eyes, everything else soft"),
  "Curious, unguarded")
P("01-4","01",(1024,700),R_D,BG_STREET,LIGHT,None,BODY_MAN,
  "He stands outside the gate in the downpour, soaked through, one hand raised against the rain",
  "",
  camera_block("tele_bokeh","from inside the gateway looking out at him",
               "Off-centre composition, him on the left third",
               "His eyeline toward the open door",
               "Focus on him, the rain-streaked street behind in bokeh"),
  "Drenched, exhausted")
P("01-5","01",(1024,700),R_D,BG_DOOR,LIGHT,BODY_HU,None,
  "She steps aside and holds the carved door open wider, tilting her head toward the inside",
  "",
  camera_block("std","from just inside the hall looking back at the open door",
               "Diagonal composition along the opening door",
               "Her eyeline toward the man off frame",
               None),
  "Quiet welcome", "进来吧，别站在雨里。")

# ============ 二 · 相处 ============
P("02-1","02",(1024,576),R_D,BG_ROOM,LIGHT,None,None,
  "The room is empty, steam rising from a copper kettle on the charcoal brazier",
  "",
  camera_block("wide_deep","in the far corner of the room looking back across it",
               "Symmetrical composition with the brazier at centre",
               None,"Focus deep across the whole room"),
  "Quiet, warm, enclosed")
P("02-2","02",(1024,700),R_D,BG_ROOM,LIGHT,BODY_HU,None,
  "She holds out a folded cotton towel toward him with both hands, her head tilted, a small polite smile",
  "",
  camera_block("std","at her chest height, slightly to her left",
               "Off-centre composition, her arms extended toward the right third",
               "Her eyeline toward him off frame",
               None),
  "Polite, professional")
P("02-3","02",(1024,700),R_D,BG_ROOM,LIGHT,None,BODY_MAN,
  "He takes the towel, water dripping from his wet hair onto the wooden floor",
  "",
  camera_block("std","at his chest height, slightly to his right",
               "Off-centre composition, his hands at the left third",
               "His eyeline down at the towel",
               None),
  "Grateful, awkward")
P("02-4","02",(1024,576),R_D,BG_ROOM,LIGHT,None,None,
  "Two celadon tea cups on the low rosewood table, steam curling up, the bronze incense burner glowing beside them",
  "",
  camera_block("macro","low over the table surface",
               "Diagonal composition along the table edge",
               None,"Focus on the near cup, the far one soft"),
  "Still, warm")
P("02-5","02",(1024,700),R_F,BG_ROOM,LIGHT,BODY_HU,None,
  "She sits on a cushion across the low table with her cup in both hands, looking at him over the rim, her expression softening",
  "",
  camera_block("tele_bokeh","across the low table at her seated eye level",
               "Centred composition, her face and shoulders in the upper third",
               "Her eyeline over the cup rim toward him",
               "Focus on her eyes, the room behind in warm bokeh"),
  "Softening, curious")

# ============ 三 · 话 ============
P("03-1","03",(1024,700),R_F,BG_ROOM,LIGHT,BODY_HU,None,
  "She leans forward across the low table, one elbow on it, chin in her hand, talking with a lazy smile",
  "",
  camera_block("tele_bokeh","across the table, slightly above her eyeline",
               "Off-centre composition, her face on the right third",
               "Her eyeline up at him",
               "Focus on her face, the room melting behind"),
  "Relaxed, teasing", "所以你走了七个国家？")
P("03-2","03",(1024,700),R_D,BG_ROOM,LIGHT,None,BODY_MAN,
  "He answers, leaning back against a red lacquered pillar with his cup, relaxed",
  "",
  camera_block("std","at his seated eye level, from her side of the table",
               "Off-centre composition, him on the left third with the pillar behind",
               "His eyeline toward her off frame",
               None),
  "Easy, tired")
P("03-3","03",(1024,1024),R_F,BG_ROOM,LIGHT,BODY_HU,None,
  "Close on her face as she listens, her smile fading into something quieter and tired, her eyes lowered to the cup",
  "",
  camera_block("tele_sharp","at her eye level, close in",
               "Centred composition, her face filling the frame",
               "Her eyeline down at the cup in her hands",
               "Focus on her lowered eyes, everything else soft"),
  "Quiet, worn")
P("03-4","03",(1024,700),R_F,BG_ROOM,LIGHT,BODY_HU,None,
  "She sets the cup down on the rosewood table and looks up at him directly",
  "",
  camera_block("tele_bokeh","at her eyeline, straight on",
               "Centred composition, her face in the middle third",
               "Her eyeline straight into the camera",
               "Focus on her eyes, the room in bokeh"),
  "Direct, vulnerable", "你也会累吧。")
P("03-5","03",(1024,700),R_D,BG_ROOM,LIGHT,BODY_HU,BODY_MAN,
  "They sit facing each other in the small pool of lantern light, neither speaking",
  "",
  camera_block("wide_mid","from the side of the room, both of them in profile",
               "Symmetrical composition, one on each side of the table",
               None,"Focus deep enough to hold both of them"),
  "Silent, charged")

# ============ 四 · 靠近 ============
P("04-1","04",(1024,700),R_D,BG_ROOM,LIGHT,BODY_HU,BODY_MAN,
  "She shifts forward off her cushion onto her knees and moves closer to him, one hand reaching for the back of his hand",
  "",
  camera_block("std","low, from beside the table",
               "Diagonal composition following her movement",
               "Her eyeline on his hand",
               None),
  "Decisive", "别动。")
P("04-2","04",(1024,576),R_F,BG_ROOM,LIGHT,BODY_HU,BODY_MAN,
  "Her hand comes to rest on top of his, her pale fingers over his knuckles",
  "",
  camera_block("macro","directly above their hands",
               "Centred composition on the joined hands",
               None,"Focus on the point where her fingers cross his"),
  "Tender, tentative")
P("04-3","04",(1024,700),R_D,BG_ROOM,LIGHT,BODY_HU,BODY_MAN,
  "She leans in and kisses him, one hand on his cheek, her eyes closed",
  "",
  camera_block("tele_bokeh","from the side, close, at their face level",
               "Off-centre composition, their faces meeting at the left third",
               "Her eyeline closed",
               "Focus on the kiss, the room melting into bokeh"),
  "Warm, urgent")
P("04-4","04",(1024,1024),R_F,BG_ROOM,LIGHT,BODY_HU,None,
  "She pulls back a little, her eyes still closed, her lips parted, breathing out, a deep blush",
  "",
  camera_block("tele_sharp","at her eyeline, close in",
               "Centred composition, her face filling the frame",
               "Her eyeline closed, lashes down",
               "Focus on her parted lips and flushed cheeks"),
  "Flushed, exposed", "……我很少这样。")

# ============ 五 · 人肉 ============
P("05-1","05",(768,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "She kneels on the mattress, her coat sliding off her shoulders and falling away, her bare breasts and naked body revealed, her head turned aside, blushing",
  "",
  camera_block("std","at her standing height, straight on",
               "Centred composition, her whole figure in frame",
               "Her eyeline turned aside, down",
               None),
  "Shy, exposed")
P("05-2","05",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "She kneels upright on the mattress facing him, her full breasts and shaved vulva fully exposed, her twin tails over her shoulders, hands on her own thighs",
  "",
  camera_block("tele_bokeh","at mattress level, directly in front of her",
               "Centred composition, her body filling the middle third",
               "Her eyeline up at him",
               "Focus on her, the room behind melting into warm bokeh"),
  "Open, waiting")
P("05-3","05",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "She lies on her back on the mattress with her pale thighs raised and spread wide open, her pussy fully visible with the labia majora parted and the inner labia shown, one arm above her head",
  "",
  camera_block("wide_mid","from above the foot of the mattress looking up her body",
               "Symmetrical composition centred on her hips",
               "Her eyeline up toward the camera",
               "Focus on her face, her body receding slightly soft"),
  "Vulnerable, willing")
P("05-4","05",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,BODY_MAN,
  "She lies on her back with her legs raised and parted, the man kneels between her thighs with his hands planted beside her ribs, his erect penis inside her with only the base visible where their bodies meet",
  "",
  camera_block("std","at mattress level, a three-quarter side angle",
               "Diagonal composition along the line of their bodies",
               "Her eyeline up at his face",
               "Focus on where their hips meet, both faces soft"),
  "Tense, joined")
P("05-5","05",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,BODY_MAN,
  "Extreme close-up where his shaft slides up into her between her labia, only the base visible, wetness glistening on her inner lips",
  "",
  camera_block("macro","at mattress level, low side angle",
               "Diagonal composition along her thigh",
               None,"Focus locked on the point where their bodies join"),
  "Intense, close")

# ============ 六 · 深入 ============
P("06-1","06",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,BODY_MAN,
  "She is on all fours with her back arched and her chest low, the man kneels behind her with his hands on her hips, his hips pressed against hers, his erect penis inside her from behind with only the base visible where their bodies meet",
  "",
  camera_block("std","rear three-quarter at mattress level",
               "Diagonal composition along her arched back",
               "Her eyeline down at the sheets",
               "Focus on her hips and the join, her face soft"),
  "Deep, rhythmic")
P("06-2","06",(1024,1024),R_F,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "Close on her face turned back over her shoulder, her mouth open, eyes half closed, hair falling loose",
  "",
  camera_block("tele_sharp","behind her shoulder, close on her face",
               "Off-centre composition, her face on the right third",
               "Her eyeline back over her shoulder toward the camera",
               "Focus on her eyes, the room behind in bokeh"),
  "Lost, flushed")
P("06-3","06",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,BODY_MAN,
  "She is on all fours with her back deeply arched, the man behind her with his chest lowered over her back, his erect penis fully inside her from behind with only the base visible, her mouth wide open and her eyes rolled back showing the whites, a deep flush across her face, sweat on her skin",
  "",
  camera_block("wide_mid","from her side at mattress level, whole bodies in frame",
               "Diagonal composition along the line of both backs",
               "Her eyeline unfocused, rolled back",
               "Focus on her face, the join soft"),
  "Overwhelmed")
P("06-4","06",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "She lies on her back with her knees raised and parted wide after sex, her whole pussy visible in the frame, "
  "thick white cum pooling in her vaginal opening and dripping down her perineum onto the sheets, "
  "the labia majora still parted and puffy, the pink inner labia clearly shown",
  "",
  camera_block("tele_sharp","directly above her hips looking down",
               "Centred composition with her vulva in the middle of the frame, her inner thighs filling the sides",
               None,"Focus on her vulva and the cum, her thighs softly out of focus"),
  "Spent, messy")
P("06-5","06",(1024,1024),R_F,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "Close on her face, her mouth open with her tongue held out flat, a thick rope of white cum lying across the flat of her tongue, a strand hanging from her lower lip to her chin",
  "",
  camera_block("macro","at her eyeline, very close",
               "Centred composition on her mouth and tongue",
               "Her eyeline down at the camera",
               "Focus on her tongue and lips, everything else soft"),
  "Dazed, messy")

# ============ 七 · 余韵 ============
P("07-1","07",(1024,1024),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "She lies on her side on the mattress, naked, thick white cum pooled on her stomach and dripping between her breasts, her pussy still visible between her parted thighs, one arm above her head, her face dazed",
  "",
  camera_block("tele_bokeh","from the side at mattress level",
               "Off-centre composition, her body stretched along the lower two thirds",
               "Her eyeline unfocused toward the camera",
               "Focus on her, the room in warm bokeh"),
  "Spent, glowing")
P("07-2","07",(1024,700),R_F,BG_MATTRESS,LIGHT,BODY_HU_NUDE,None,
  "Close on her face, a thick splash of white cum across her cheek and over her lips, one drop running to her chin, her eyes half closed",
  "",
  camera_block("tele_sharp","at her eyeline, close in",
               "Centred composition, her face filling the frame",
               "Her eyeline half closed toward the camera",
               "Focus on her cheek and lips"),
  "Dazed, satisfied")
P("07-3","07",(1024,700),R_N,BG_MATTRESS,LIGHT,BODY_HU_NUDE,BODY_MAN,
  "She curls against him on the mattress, her head on his chest, her eyes closed, a soft satisfied smile",
  "",
  camera_block("std","from the foot of the mattress, low",
               "Centred composition, the two of them in the middle third",
               "Her eyeline closed",
               None),
  "Safe, quiet")
P("07-4","07",(1024,700),R_N,BG_DAWN,DAWN,BODY_HU_NUDE,BODY_MAN,
  "They lie together on the mattress under a pale silk quilt pulled up over their hips, "
  "the woman in front on her side with her back to his chest, the man's arm over her waist, "
  "both asleep with their eyes closed and their faces turned toward the camera",
  "",
  camera_block("wide_mid","from the foot of the mattress at a low angle",
               "Centred composition with the two of them in the middle third",
               "Both eyelines closed","Focus deep enough to hold both faces"),
  "Cold dawn, quiet, spent")


def build_prompt(key):
    from prompt_spec import explicit, scene, MEDIUM, _join, STYLE_TAIL
    p = PANELS[key]
    if not p["body_f"] and not p["body_m"]:
        return scene(p["act"], p["cam"], p["env"], p["mood"], p["light"])
    if p["body_f"] and not p["body_m"]:
        from prompt_spec import solo
        return solo(p["body_f"], p["act"], p["cam"], p["env"], p["mood"], p["arousal"], p["light"])
    return explicit(p["act"], p["cam"], p["env"], p["mood"], p["body_f"], p["body_m"],
                    p["arousal"], p["light"])


if __name__ == "__main__":
    import collections
    print("格数", len(PANELS))
    print("参考图", dict(collections.Counter(v["ref"] for v in PANELS.values())))
    lens_kinds = []
    for k, v in PANELS.items():
        for name in ["wide_deep","wide_mid","std","tele_bokeh","tele_sharp","macro"]:
            if v["cam"].startswith(("24mm" if name=="wide_deep" else "",)) or name in v["cam"][:40]:
                lens_kinds.append(name); break
    print("镜头分布", dict(collections.Counter(lens_kinds)))

