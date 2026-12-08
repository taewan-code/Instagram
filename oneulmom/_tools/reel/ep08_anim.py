C = "/home/claude/toon/ep8/anim/clips"
import os
def clip(k, prefer="veo"):
    v = f"{C}/p{k}_veo.mp4"
    return v if (prefer == "veo" and os.path.exists(v)) else f"{C}/p{k}_still.mp4"

EP = {
    "work": "/home/claude/toon/ep8/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep8/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        # 1컷 훅: 원본 구도 전체가 보이게 그림+확대(Veo A는 오늘이가 잘려서 5컷에만 씀)
        {"clip": clip("A1", "still") if os.path.exists(f"{C}/pA1_veo.mp4") is False else f"{C}/pA1_veo.mp4", "start": 0.0, "dur": 2.3, "narr": "오후 4시, 팀 회의.",
         "els": [{"kind": "sfx", "t": 0.4, "pos": (300, 1010), "text": "토닥 토닥", "size": 54}]},
        {"clip": clip("B"), "start": 0.5, "dur": 3.6, "narr": "오전 9시, 엘리베이터.", "music": "lullaby", "clip_vol": 0.5,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (560, 560), "text": "자장~ 자장~\n우리 아기~", "tail": (570, 690), "size": 50},
                 {"kind": "sfx", "t": 1.2, "pos": (90, 520), "text": "?", "size": 90},
                 {"kind": "sfx", "t": 1.5, "pos": (930, 560), "text": "?", "size": 90}]},
        {"clip": clip("C"), "start": 0.5, "dur": 3.5, "narr": "오전 11시.", "zoom": (500, 800, 1.2, 1.2),
         "els": [{"kind": "bubble", "t": 0.3, "pos": (270, 630), "text": "후~ 후~\n뜨거우니까 조심~", "tail": (250, 820), "size": 46},
                 {"kind": "bubble", "t": 1.6, "pos": (790, 530), "text": "…고, 고마워요?", "tail": (880, 700), "size": 44}]},
        {"clip": clip("D"), "start": 0.5, "dur": 3.7, "narr": "오후 2시, 신입 첫 발표.", "zoom": (450, 800, 1.2, 1.2),
         "els": [{"kind": "sfx", "t": 0.1, "pos": (330, 1180), "text": "짝짝짝!", "size": 66},
                 {"kind": "bubble", "t": 0.3, "pos": (560, 560), "text": "우와~ 잘했어요~\n최고!!", "tail": (690, 740), "size": 50, "shout": True},
                 {"kind": "bubble", "t": 1.4, "pos": (935, 640), "text": "(…엄마?)", "tail": (950, 800), "size": 40, "dashed": True},
                 {"kind": "punch", "t": 2.2, "text": "리액션은 쌍둥이 전용이었는데.", "y": 1640}]},
        {"clip": clip("A"), "start": 2.0, "dur": 3.8, "narr": "다시, 오후 4시.", "zoom": (500, 900, 1.0, 1.3),
         "els": [{"kind": "bubble", "t": 0.9, "pos": (690, 540), "text": "오늘이 씨… 지금\n나 재우는 거예요?", "tail": (640, 660), "size": 44, "shout": True},
                 {"kind": "bubble", "t": 2.4, "pos": (215, 720), "text": "(우리 아가들\n잘 있을라나…)", "tail": (250, 880), "size": 40, "dashed": True}]},
        {"clip": clip("E"), "start": 0.0, "dur": 5.2, "narr": "그날 밤.",
         "els": [{"kind": "bubble", "t": 0.4, "pos": (610, 470), "text": "(회사에선 이상한 사람…)", "tail": (600, 720), "size": 42, "dashed": True},
                 {"kind": "bubble", "t": 1.9, "pos": (760, 610), "text": "(여기선 토닥 장인)", "tail": (690, 740), "size": 42, "dashed": True},
                 {"kind": "punch", "t": 3.2, "text": "토닥토닥은 원래 주인한테.", "y": 1640}]},
    ],
}
OUT = "/home/claude/toon/ep8/anim/oneulmom_08_anim.mp4"
