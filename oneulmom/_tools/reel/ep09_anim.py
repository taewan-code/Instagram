C = "/home/claude/toon/ep9/anim/clips"
import os
def clip(k, prefer="veo"):
    v = f"{C}/p{k}_veo.mp4"
    return v if (prefer == "veo" and os.path.exists(v)) else f"{C}/p{k}_still.mp4"

Z = (540, 820, 1.18, 1.22)   # 위아래 늘린 띠 잘라내기
EP = {
    "work": "/home/claude/toon/ep9/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep9/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B", "still"), "start": 0.0, "dur": 3.2, "narr": "10분 전.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (700, 520), "text": "지금이다, 나 화장실\n좀 다녀올게!", "tail": (735, 660), "size": 44},
                 {"kind": "bubble", "t": 1.6, "pos": (250, 600), "text": "어, 응~", "tail": (260, 720), "size": 40}]},
        {"clip": clip("C"), "start": 0.3, "dur": 3.2, "narr": "30초 뒤.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.2, "pos": (520, 640), "text": "마마~!! 마마~!!", "tail": (600, 820), "size": 52, "shout": True},
                 {"kind": "sfx", "t": 0.8, "pos": (900, 1000), "text": "쾅쾅쾅", "size": 60}]},
        {"clip": clip("A"), "start": 0.5, "dur": 3.2, "narr": "1차 택배.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.3, "pos": (860, 880), "text": "쏙", "size": 70},
                 {"kind": "bubble", "t": 1.3, "pos": (400, 560), "text": "…고마워.", "tail": (420, 700), "size": 44}]},
        {"clip": clip("D"), "start": 0.5, "dur": 3.6, "narr": "2차 택배.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.3, "pos": (820, 860), "text": "부릉부릉", "size": 54},
                 {"kind": "bubble", "t": 1.2, "pos": (400, 560), "text": "(…또?)", "tail": (320, 800), "size": 42, "dashed": True},
                 {"kind": "punch", "t": 2.0, "text": "문은 막아도 택배는 온다.", "y": 1640}]},
        {"clip": clip("E", "veo"), "start": 0.3, "dur": 5.0, "narr": "1분 뒤, 거실.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.5, "pos": (300, 560), "text": "여보, 리모컨\n어딨어?", "tail": (290, 760), "size": 44},
                 {"kind": "sfx", "t": 1.6, "pos": (540, 1380), "text": "마마~!", "size": 56},
                 {"kind": "punch", "t": 2.8, "text": "엄마 1분 = 택배 4건.", "y": 1640}]},
    ],
}
OUT = "/home/claude/toon/ep9/anim/oneulmom_09_anim.mp4"
