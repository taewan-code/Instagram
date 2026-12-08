C = "/home/claude/toon/ep17/anim/clips"
B = "/home/claude/toon/ep17/b"
import os
def clip(k, order=("veo", "puppet", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)

EP = {
    "work": "/home/claude/toon/ep17/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep17/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 3.8, "narr": "토요일 오후, 오늘도 쟁탈전.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.3, "pos": (230, 1010), "text": "으앙~!", "size": 62},
                 {"kind": "sfx", "t": 0.6, "pos": (860, 1010), "text": "내 꺼!", "size": 62},
                 {"kind": "bubble", "t": 1.4, "pos": (830, 440), "text": "(하나 갖고\n또 시작이네…)", "tail": (680, 560), "size": 38, "dashed": True}]},
        {"clip": clip("C"), "start": 2.3, "dur": 4.4, "narr": "그래서 샀다. 완전히 똑같은 걸로.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (540, 780), "text": "자, 하나씩!\n이제 싸울 일 없지?", "tail": (540, 660), "size": 42},
                 {"kind": "cart", "t": 2.0, "y": 1180, "title": "주문 완료",
                  "items": [(f"{B}/prod_phone.png", "아기 토끼 장난감폰 (핑크)", "19,000원"),
                            (f"{B}/prod_phone.png", "아기 토끼 장난감폰 (핑크)", "19,000원")],
                  "total": "38,000원", "button": "평화 구매 완료!"}]},
        {"clip": clip("D"), "start": 0.0, "dur": 4.2, "narr": "3초 뒤.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.2, "pos": (230, 1010), "text": "으앙~!", "size": 62},
                 {"kind": "sfx", "t": 0.4, "pos": (860, 1010), "text": "이거!!", "size": 62},
                 {"kind": "bubble", "t": 1.3, "pos": (830, 440), "text": "(…둘 다\n똑같은 건데?)", "tail": (680, 560), "size": 40, "dashed": True}]},
        {"clip": clip("E"), "start": 0.0, "dur": 4.6, "narr": "진짜 원한 건 따로 있었다.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (400, 430), "text": "어? 이거?", "tail": (690, 540), "size": 44},
                 {"kind": "bubble", "t": 1.2, "pos": (230, 700), "text": "(…그럼 그렇지)", "tail": (170, 830), "size": 36, "dashed": True},
                 {"kind": "punch", "t": 2.2, "text": "애들은 장난감 말고, 남의 손에 있는 걸 원한다.", "y": 1710}]},
        {"clip": clip("F"), "start": 0.0, "dur": 5.0, "narr": "그날 밤.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (790, 430), "text": "내가 먼저\n잡았거든?", "tail": (800, 560), "size": 40},
                 {"kind": "bubble", "t": 1.2, "pos": (280, 440), "text": "내 꺼야!", "tail": (330, 580), "size": 44},
                 {"kind": "punch", "t": 2.6, "text": "쌍둥이 싸움의 원조는, 따로 있었다.", "y": 1710}]},
    ],
}
OUT = "/home/claude/toon/ep17/anim/oneulmom_17t_anim.mp4"
