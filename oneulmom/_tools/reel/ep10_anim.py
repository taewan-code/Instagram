C = "/home/claude/toon/ep10/anim/clips"
import os
def clip(k, order=("veo", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)
EP = {
    "work": "/home/claude/toon/ep10/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep10/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.3, "dur": 3.6, "narr": "저녁 7시.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (300, 560), "text": "여보~\n뭐 도와줄까?", "tail": (300, 760), "size": 46},
                 {"kind": "bubble", "t": 1.6, "pos": (740, 560), "text": "(…보면 몰라?)", "tail": (650, 790), "size": 44, "dashed": True}]},
        {"clip": clip("C"), "start": 0.0, "dur": 3.8, "narr": "설거지 시작.", "zoom": (540, 1920, 1.2, 1.22),
         "els": [{"kind": "bubble", "t": 0.2, "pos": (560, 420), "text": "세제 어딨어?", "tail": (690, 560), "size": 42},
                 {"kind": "bubble", "t": 0.9, "pos": (260, 560), "text": "수세미는?", "tail": (640, 760), "size": 42},
                 {"kind": "bubble", "t": 1.6, "pos": (840, 680), "text": "이 그릇\n어디 넣어?", "tail": (760, 790), "size": 42},
                 {"kind": "punch", "t": 2.4, "text": "설거지 10분, 대답 10분.", "y": 1640}]},
        {"clip": clip("D"), "start": 0.0, "dur": 3.6, "narr": "20분 뒤.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (330, 500), "text": "다 했다~\n칭찬해줘~", "tail": (330, 640), "size": 46},
                 {"kind": "bubble", "t": 1.5, "pos": (800, 560), "text": "(젖병은…?)", "tail": (960, 1020), "size": 44, "dashed": True}]},
        {"clip": clip("E"), "start": 0.3, "dur": 4.6, "narr": "밤 10시.", "zoom": (540, 820, 1.18, 1.22),
         "els": [{"kind": "bubble", "t": 0.3, "pos": (330, 640), "text": "오늘 나\n많이 도와줬지?", "tail": (300, 840), "size": 44},
                 {"kind": "bubble", "t": 1.8, "pos": (720, 600), "text": "도와준 게 아니라,\n원래 같이 하는 거야.", "tail": (820, 800), "size": 40}]},
        {"clip": clip("F"), "start": 0.0, "dur": 5.0, "narr": "다음 날 아침.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (800, 480), "text": "젖병 → 소독기\n세제 → 싱크대 아래", "tail": (990, 760), "size": 36, "dashed": True},
                 {"kind": "punch", "t": 2.2, "text": "그래도, 오늘은 안 물어봤다.", "y": 1640}]},
    ],
}
OUT = "/home/claude/toon/ep10/anim/oneulmom_10_anim.mp4"
