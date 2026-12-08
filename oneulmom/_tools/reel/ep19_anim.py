C = "/home/claude/toon/ep19/anim/clips"
import os
def clip(k, order=("veo", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)

EP = {
    "work": "/home/claude/toon/ep19/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep19/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 4.6, "narr": "쌍둥이 감기 3일째.", "zoom": Z,
         "els": [{"kind": "hook", "t": 0.0, "until": 2.2, "text": "아기 둘이 감기에 걸렸다.\n환자는 셋이다.", "y": 1300, "size": 74},
                 {"kind": "bubble", "t": 2.3, "pos": (720, 460), "text": "(3일째 못 잤다…)", "tail": (740, 600), "size": 40, "dashed": True},
                 {"kind": "sfx", "t": 2.8, "pos": (230, 880), "text": "꺄르르~", "size": 56}]},
        {"clip": clip("C"), "start": 0.0, "dur": 4.0, "narr": "그때, 남편이 퇴근했다.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.3, "pos": (920, 700), "text": "훌쩍", "size": 56},
                 {"kind": "bubble", "t": 0.9, "pos": (420, 450), "text": "여보…\n나 콧물 나…", "tail": (690, 520), "size": 42}]},
        {"clip": clip("D"), "start": 0.0, "dur": 4.6, "narr": "10분 뒤.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (620, 440), "text": "나 죽을 것 같아…\n죽 좀 끓여줄래?", "tail": (900, 720), "size": 40},
                 {"kind": "sfx", "t": 2.0, "pos": (300, 860), "text": "꺄~!", "size": 60}]},
        {"clip": clip("E"), "start": 0.0, "dur": 4.6, "narr": "체온을 재 봤다.", "zoom": Z,
         "els": [{"kind": "timer", "t": 0.3, "text": "쌍둥이 38.2℃", "y": 1380, "size": 64, "color": (240, 70, 70)},
                 {"kind": "timer", "t": 1.0, "text": "남편 36.9℃", "y": 1520, "size": 64, "color": (90, 150, 230)},
                 {"kind": "sfx", "t": 0.6, "pos": (820, 430), "text": "끙끙…", "size": 52},
                 {"kind": "punch", "t": 2.0, "text": "아기는 놀면서 앓고, 남편은 유언 쓴다.", "y": 1710}]},
        {"clip": clip("F"), "start": 0.0, "dur": 5.0, "narr": "결국.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (840, 760), "text": "여보,\n소아과 같이 갈래?", "tail": (720, 640), "size": 40},
                 {"kind": "sfx", "t": 1.3, "pos": (190, 420), "text": "콜록!", "size": 60},
                 {"kind": "bubble", "t": 1.9, "pos": (190, 860), "text": "…응.", "tail": (250, 700), "size": 40},
                 {"kind": "punch", "t": 2.6, "text": "우리 집 환자는 셋이다.", "y": 1710}]},
    ],
}
OUT = "/home/claude/toon/ep19/anim/oneulmom_19_anim.mp4"
