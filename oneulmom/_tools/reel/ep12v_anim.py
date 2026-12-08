C = "/home/claude/toon/ep12/anim/clips"
import os
def clip(k, order=("veo", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)   # 위아래 늘린 띠 잘라내기
EP = {
    "work": "/home/claude/toon/ep12/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep12/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 3.5, "narr": "기저귀 갈기.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (360, 690), "text": "은이야!!\n그거 내놔!!", "tail": (420, 930), "size": 46}]},
        {"clip": clip("C"), "start": 0.0, "dur": 3.5, "narr": "재우기.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.3, "pos": (230, 760), "text": "으앙!", "size": 80},
                 {"kind": "sfx", "t": 0.9, "pos": (560, 880), "text": "번쩍", "size": 64},
                 {"kind": "punch", "t": 1.6, "text": "하나가 울면, 둘이 운다.", "y": 1640}]},
        {"clip": clip("D"), "start": 0.0, "dur": 3.5, "narr": "안아주기.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (880, 1070), "text": "마마!!", "tail": (790, 1190), "size": 50},
                 {"kind": "bubble", "t": 1.3, "pos": (890, 600), "text": "(팔 하나만\n더…)", "tail": (720, 520), "size": 42, "dashed": True}]},
        {"clip": clip("E"), "start": 0.0, "dur": 5.2, "narr": "밥 먹이기.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (560, 660), "text": "왼쪽, 오른쪽,\n왼쪽…", "tail": (580, 890), "size": 44},
                 {"kind": "punch", "t": 3.0, "text": "엄마 밥은 오늘도 마지막 순서.", "y": 1640}]},
        {"clip": clip("F"), "start": 0.0, "dur": 4.5, "narr": "밤 10시.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (560, 620), "text": "(…그래도 너희는\n서로가 있네.)", "tail": (760, 860), "size": 42, "dashed": True},
                 {"kind": "punch", "t": 2.3, "text": "힘든 건 4배, 귀여운 것도 4배.", "y": 1640}]},
    ],
}
OUT = "/home/claude/toon/ep12/anim/oneulmom_12_anim_veo.mp4"
