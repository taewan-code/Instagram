C = "/home/claude/toon/ep14/anim/clips"
B = "/home/claude/toon/ep14/b"
import os
def clip(k, order=("veo", "puppet", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)
EP = {
    "work": "/home/claude/toon/ep14/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep14/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 3.6, "narr": "아침 7시.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.6, "pos": (520, 430), "text": "(한우 1++…\n내 아침은 바나나 꼬다리)", "tail": (590, 610), "size": 40, "dashed": True}]},
        {"clip": clip("C"), "start": 0.0, "dur": 4.8, "narr": "점심 12시. 회사.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.2, "pos": (560, 330), "text": "점심 먹으러 가요~", "tail": (850, 410), "size": 40},
                 {"kind": "cart", "t": 1.0, "until": 2.9, "y": 432,
                  "items": [(f"{B}/prod1.png", "한우 1++ 안심 다짐육 200g ×3", "106,200원"),
                            (f"{B}/prod2.png", "유기농 아기치즈 1단계 100매", "39,500원"),
                            (f"{B}/prod3.png", "유기농 우유 125ml 24팩 ×2", "38,400원")],
                  "total": "184,100원", "button": "결제 완료!"},
                 {"kind": "punch", "t": 3.0, "text": "장바구니 18만 4천 원. 내 점심 1,500원.", "y": 1710}]},
        {"clip": clip("D"), "start": 0.0, "dur": 4.0, "narr": "저녁 7시.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (200, 820), "text": "마마! 마마!", "tail": (380, 1010), "size": 44, "shout": True},
                 {"kind": "punch", "t": 2.0, "text": "엄마 밥 = 애들이 남긴 거.", "y": 1710}]},
        {"clip": clip("E"), "start": 0.0, "dur": 4.0, "narr": "밤 10시.", "zoom": Z,
         "els": [{"kind": "sfx", "t": 0.8, "pos": (720, 1030), "text": "으앙~", "size": 76},
                 {"kind": "punch", "t": 2.1, "text": "라면은 불고, 엄마는 간다.", "y": 1710}]},
        {"clip": clip("F"), "start": 0.0, "dur": 4.6, "narr": "다음 날 아침.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.5, "pos": (250, 720), "text": "마마, 아~", "tail": (290, 930), "size": 46},
                 {"kind": "punch", "t": 2.3, "text": "그래도 이 한 숟갈이, 세상에서 제일 비싼 밥.", "y": 1710}]},
    ],
}
OUT = "/home/claude/toon/ep14/anim/oneulmom_14_anim.mp4"
