C = "/home/claude/toon/ep15/anim/clips"
TH = "/home/claude/toon/ep15/b"
import os
def clip(k, order=("veo", "puppet", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)
ZD = (540, 960, 1.0, 1.04)   # 위아래 2단 컷은 거의 확대하지 않음
EP = {
    "work": "/home/claude/toon/ep15/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep15/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 4.2, "narr": "토요일 오전, 엘리베이터.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (735, 520), "text": "어머~ 아빠가 애를 다 보네!\n요즘 아빠들 대단해~", "tail": (900, 740), "size": 40},
                 {"kind": "bubble", "t": 1.9, "pos": (300, 1520), "text": "(…짐은 내가\n다 들었는데)", "tail": (170, 1330), "size": 40, "dashed": True}]},
        {"clip": clip("C"), "start": 0.0, "dur": 4.2, "narr": "월요일 오전, 같은 엘리베이터.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (760, 520), "text": "아이고~ 애 양말은?\n발 시렵겠네~", "tail": (850, 790), "size": 42},
                 {"kind": "punch", "t": 2.4, "text": "같은 엘리베이터, 다른 대사.", "y": 1710}]},
        {"clip": clip("D"), "start": 0.0, "dur": 4.6, "narr": "소아과.", "zoom": ZD,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (790, 800), "text": "아버님 혼자 오셨어요?\n대단하시다~", "tail": (860, 520), "size": 38},
                 {"kind": "bubble", "t": 2.2, "pos": (780, 1760), "text": "어머님, 접종 수첩은요?", "tail": (860, 1460), "size": 38}]},
        {"clip": clip("E"), "start": 0.0, "dur": 4.8, "narr": "시댁 단톡방.", "zoom": Z,
         "els": [{"kind": "kakao", "t": 0.2, "until": 1.5, "y": 440, "name": "남편", "when": "오후 7:12", "text": "애들 저녁 다 먹였어요~", "thumb": f"{TH}/thumb_dad.png"},
                 {"kind": "kakao", "t": 1.5, "y": 440, "name": "어머님", "when": "오후 7:13", "text": "우리 아들 최고!! 애 아빠가 고생이 많다~"},
                 {"kind": "bubble", "t": 2.4, "pos": (330, 1090), "text": "(지난주 내 사진 30장엔\n'애 옷이 얇다'…)", "tail": (690, 960), "size": 38, "dashed": True},
                 {"kind": "punch", "t": 3.3, "text": "아빠 육아 1장 = 엄마 육아 30장.", "y": 1710}]},
        {"clip": clip("F"), "start": 0.0, "dur": 5.4, "narr": "그날 밤.", "zoom": Z,
         "els": [{"kind": "kakao", "t": 0.3, "y": 880, "name": "남편", "when": "오후 10:03", "text": "엄마, 칭찬은 오늘이한테 해주세요. 매일 둘 다 혼자 보는 건 오늘이예요."},
                 {"kind": "bubble", "t": 2.2, "pos": (560, 1240), "text": "마마! 짝짝짝!", "tail": (360, 1380), "size": 44, "shout": True},
                 {"kind": "punch", "t": 3.3, "text": "알아주는 사람 하나면, 버틸 만하다.", "y": 1710}]},
    ],
}
OUT = "/home/claude/toon/ep15/anim/oneulmom_15_anim.mp4"
