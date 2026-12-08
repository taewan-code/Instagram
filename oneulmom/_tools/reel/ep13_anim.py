C = "/home/claude/toon/ep13/anim/clips"
TH = "/home/claude/toon/ep13/b"
import os
def clip(k, order=("veo", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)
EP = {
    "work": "/home/claude/toon/ep13/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep13/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 3.6, "narr": "저녁 6시 반.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.1, "pos": (170, 800), "text": "마마~!", "tail": (280, 990), "size": 46},
                 {"kind": "kakao", "t": 0.6, "y": 1460, "name": "남편", "when": "오후 6:31", "text": "여보 미안ㅠ 연말 회식 잡혔어! 일찍 갈게~"},
                 {"kind": "bubble", "t": 1.7, "pos": (860, 430), "text": "(…일찍?)", "tail": (660, 470), "size": 46, "dashed": True}]},
        {"clip": clip("C"), "start": 0.0, "dur": 4.0, "narr": "1차.", "zoom": Z,
         "els": [{"kind": "kakao", "t": 0.2, "y": 1470, "name": "남편", "when": "오후 7:42", "text": "1차 삼겹살 끝~ 2차 간대ㅋㅋ", "thumb": f"{TH}/thumb1.png"},
                 {"kind": "sfx", "t": 1.1, "pos": (120, 560), "text": "첨벙!!", "size": 96}]},
        {"clip": clip("D"), "start": 0.0, "dur": 4.0, "narr": "2차.", "zoom": Z,
         "els": [{"kind": "kakao", "t": 0.2, "y": 380, "name": "남편", "when": "오후 9:15", "text": "노래방 왔어~", "thumb": f"{TH}/thumb2.png"},
                 {"kind": "bubble", "t": 1.2, "pos": (860, 760), "text": "(나도 노래 중이다…\n자장가 37곡째)", "tail": (680, 720), "size": 40, "dashed": True},
                 {"kind": "punch", "t": 2.4, "text": "노래는 둘 다 하는 중.", "y": 1710}]},
        {"clip": clip("E"), "start": 0.0, "dur": 4.0, "narr": "3차. 밤 12시.", "zoom": Z,
         "els": [{"kind": "kakao", "t": 0.5, "y": 1280, "name": "남편", "when": "오전 12:04", "text": "여보… 택시가 안 잡혀ㅠㅠ 데리러 와줄 수 있어?"},
                 {"kind": "bubble", "t": 1.6, "pos": (400, 440), "text": "……", "tail": (640, 540), "size": 50},
                 {"kind": "punch", "t": 2.5, "text": "3차는 엄마 호출.", "y": 1710}]},
        {"clip": clip("F"), "start": 0.0, "dur": 4.6, "narr": "다음 날 밤.", "zoom": Z,
         "els": [{"kind": "kakao", "t": 0.2, "y": 1290, "name": "오늘이", "when": "오후 7:50", "text": "1차 끝~ 2차 간대ㅋㅋ", "thumb": f"{TH}/thumb3.png"},
                 {"kind": "bubble", "t": 0.9, "pos": (210, 700), "text": "빠빠! 빠빠!", "tail": (240, 900), "size": 44, "shout": True},
                 {"kind": "bubble", "t": 1.8, "pos": (380, 420), "text": "(…일찍 온다며?)", "tail": (610, 480), "size": 42, "dashed": True},
                 {"kind": "punch", "t": 2.8, "text": "공평하게, 오늘은 엄마가 1차.", "y": 1710}]},
    ],
}
OUT = "/home/claude/toon/ep13/anim/oneulmom_13_anim.mp4"
