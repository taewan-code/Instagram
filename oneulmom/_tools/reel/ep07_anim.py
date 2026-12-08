C = "/home/claude/toon/ep7/anim/clips"
# 영상 한도 때문에 B·D·E는 임시로 그림+카메라 확대(p*_still.mp4). Veo 클립이 나오면 p*_veo.mp4로 바꾼다.
import os
def clip(k):
    v = f"{C}/p{k}_veo.mp4"
    return v if os.path.exists(v) else f"{C}/p{k}_still.mp4"

EP = {
    "work": "/home/claude/toon/ep7/anim",
    "mood": "cute",
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("A"), "start": 0.3, "dur": 2.4, "narr": "토요일 오후 4시.",
         "els": [{"kind": "hook", "t": 0.0, "text": "남편한테 쌍둥이\n1시간 맡겼더니", "size": 92, "y": 378}]},
        {"clip": clip("B"), "start": 0.0, "dur": 3.2, "narr": "1시간 전.",
         "els": [{"kind": "bubble", "t": 0.3, "pos": (250, 640), "text": "(진짜\n괜찮겠지…?)", "size": 44, "dashed": True},
                 {"kind": "bubble", "t": 1.1, "pos": (545, 460), "text": "걱정 마!\n나 육아 고수야.", "tail": (740, 560), "size": 50}]},
        {"clip": clip("C"), "start": 0.5, "dur": 3.2, "narr": "10분 뒤.",
         "els": [{"kind": "sfx", "t": 0.2, "pos": (60, 980), "text": "휘리릭~", "size": 70},
                 {"kind": "bubble", "t": 0.8, "pos": (560, 560), "text": "와~ 첫눈이다~!!", "tail": (560, 740), "size": 56, "shout": True}]},
        {"clip": clip("D"), "start": 0.0, "dur": 3.6, "narr": "30분 뒤.",
         "els": [{"kind": "sfx", "t": 0.2, "pos": (790, 640), "text": "철퍽!", "size": 70},
                 {"kind": "bubble", "t": 0.7, "pos": (215, 570), "text": "이건 자기주도\n식사 교육이야.", "tail": (420, 650), "size": 44},
                 {"kind": "punch", "t": 2.0, "text": "아빠식 교육 철학.", "y": 1640}]},
        {"clip": clip("A"), "start": 3.0, "dur": 3.8, "narr": "다시, 지금.", "zoom": (560, 1000, 1.0, 1.35),
         "els": [{"kind": "bubble", "t": 1.0, "pos": (840, 560), "text": "1시간 동안\n뭐 한 거야…?!", "tail": (690, 640), "size": 50, "shout": True},
                 {"kind": "bubble", "t": 2.3, "pos": (790, 1580), "text": "애들 웃는 거\n봤지~?", "tail": (240, 1700), "size": 46}]},
        {"clip": clip("E"), "start": 0.0, "dur": 5.2, "narr": "그날 밤.",
         "els": [{"kind": "bubble", "t": 0.5, "pos": (600, 520), "text": "(사진 312장…\n전부 웃는 얼굴이네)", "size": 44, "dashed": True},
                 {"kind": "bubble", "t": 2.3, "pos": (650, 800), "text": "(…다음 주에도\n미용실 가야겠다)", "size": 44, "dashed": True},
                 {"kind": "punch", "t": 3.4, "text": "집은 망했지만, 애들은 웃었다.", "y": 1640}]},
    ],
}
OUT = "/home/claude/toon/ep7/anim/oneulmom_07_anim.mp4"
