C = "/home/claude/toon/ep11/anim/clips"
import os
def clip(k, order=("veo", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)   # 위아래 늘린 띠 잘라내기
EP = {
    "work": "/home/claude/toon/ep11/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep11/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 3.6, "narr": "밤 11시. 만들기.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (300, 640), "text": "(내일 먹일 거…\n지금 해놔야 해)", "tail": (420, 820), "size": 42, "dashed": True}]},
        {"clip": clip("C"), "start": 0.0, "dur": 3.6, "narr": "다음 날 점심.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.3, "pos": (230, 760), "text": "퉤!", "size": 80},
                 {"kind": "sfx", "t": 0.9, "pos": (860, 700), "text": "철퍽", "size": 70},
                 {"kind": "punch", "t": 1.8, "text": "2시간이, 3초 만에.", "y": 1640}]},
        {"clip": clip("D"), "start": 0.0, "dur": 4.0, "narr": "그래도. 먹이기.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (560, 620), "text": "슝~ 아~\n옳지, 옳지…", "tail": (560, 800), "size": 44},
                 {"kind": "bubble", "t": 1.8, "pos": (840, 680), "text": "(한 숟가락만…\n제발)", "tail": (700, 860), "size": 40, "dashed": True}]},
        {"clip": clip("E"), "start": 0.0, "dur": 3.6, "narr": "그리고 치우기.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (700, 700), "text": "(하아…)", "tail": (620, 900), "size": 44, "dashed": True}]},
        {"clip": clip("F"), "start": 0.0, "dur": 5.0, "narr": "그날 밤. 다음 끼니.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (300, 620), "text": "(내일은\n뭐 먹이지…)", "tail": (480, 800), "size": 44, "dashed": True},
                 {"kind": "punch", "t": 2.2, "text": "한 끼 2시간 × 삼시세끼 = 6시간.", "y": 1640}]},
    ],
}
OUT = "/home/claude/toon/ep11/anim/oneulmom_11_anim.mp4"
