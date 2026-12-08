C = "/home/claude/toon/ep16/anim/clips"
import os
def clip(k, order=("veo", "puppet", "gpt", "still")):
    for kind in order:
        p = f"{C}/p{k}_{kind}.mp4"
        if os.path.exists(p):
            return p

Z = (540, 960, 1.15, 1.2)

def countdown(t0, t1, y, size=92, x=540, end="0:00", start_sec=300, steps=None, color=(255, 92, 122)):
    """5:00 → 0:00 스톱워치. 첫 칸은 팝, 나머지는 조용히 바뀜."""
    if steps is None:
        steps = int((t1 - t0) * 24)   # 프레임마다 숫자가 바뀌게: 초가 빠르게 흘러가는 느낌
    out = []
    for i in range(steps + 1):
        sec = round(start_sec * (1 - i / steps))
        txt = f"{sec // 60}:{sec % 60:02d}"
        ti = t0 + (t1 - t0) * i / steps
        tn = t0 + (t1 - t0) * (i + 1) / steps if i < steps else None
        out.append({"kind": "timer" if i == 0 else "timerx", "t": ti, "until": tn, "text": txt, "y": y, "x": x, "size": size, "color": color})
    return out

EP = {
    "work": "/home/claude/toon/ep16/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep16/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": clip("B"), "start": 0.0, "dur": 3.8, "narr": "토요일 오후 2시, 쌍둥이 낮잠 성공.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (330, 450), "text": "우리 딱 5분만 쉬자~", "tail": (290, 580), "size": 42},
                 {"kind": "timer", "t": 1.5, "text": "5:00", "y": 1540}]},
        {"clip": clip("C"), "start": 0.0, "dur": 4.2, "narr": "아빠의 5분.", "zoom": Z,
         "els": countdown(0.3, 3.7, 1540) + [
                 {"kind": "bubble", "t": 0.8, "pos": (330, 440), "text": "아~ 이게 행복이지~", "tail": (260, 590), "size": 42}]},
        {"clip": clip("D"), "start": 0.0, "dur": 5.2, "narr": "엄마의 5분.", "zoom": Z,
         "els": countdown(0.3, 4.6, 1470, size=70) + [
                 {"kind": "checklist", "t": 0.6, "pos": (36, 300), "width": 430, "title": "오늘 할 일", "size": 36,
                  "items": [("예방접종 예약", False), ("이유식 재료", True), ("어린이집 서류", False)]},
                 {"kind": "bubble", "t": 1.8, "pos": (800, 430), "text": "(쉬는 중…\n쉬는 중이야…)", "tail": (680, 560), "size": 38, "dashed": True},
                 {"kind": "punch", "t": 3.2, "text": "앉아 있다고 쉬는 게 아니다.", "y": 1710}]},
        {"clip": clip("E"), "start": 0.0, "dur": 2.95, "narr": "정확히 5분 뒤.", "zoom": Z,
         "els": [{"kind": "timer", "t": 0.05, "text": "0:00", "y": 1560},
                 {"kind": "bubble", "t": 0.15, "pos": (330, 440), "text": "아~ 푹 쉬었다!\n여보도 좀 쉬었어?", "tail": (250, 570), "size": 40},
                 {"kind": "bubble", "t": 1.0, "pos": (790, 720), "text": "…응, 쉬었지.", "tail": (760, 560), "size": 40},
                 {"kind": "sfx", "t": 1.7, "pos": (820, 470), "text": "마마~!", "size": 64}]},
        {"clip": clip("F", order=("eyes", "veo", "still")), "start": 0.0, "dur": 5.2, "narr": "그날 밤.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.4, "pos": (330, 430), "text": "이번엔 진짜\n푹 쉬어.", "tail": (330, 600), "size": 38},
                 {"kind": "sfx", "t": 2.9, "pos": (850, 470), "text": "쿨…", "size": 60},
                 {"kind": "punch", "t": 3.3, "text": "진짜 휴식은, 누가 대신 해줄 때 온다.", "y": 1710}]},
    ],
}
OUT = "/home/claude/toon/ep16/anim/oneulmom_16_anim.mp4"
