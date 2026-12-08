C = "/home/claude/toon/ep16/anim/clips"
Z = (540, 960, 1.15, 1.2)

def countdown(t0, t1, y, size=92, x=540, start_sec=300, steps=None, color=(255, 92, 122)):
    if steps is None:
        steps = int((t1 - t0) * 24)
    out = []
    for i in range(steps + 1):
        sec = round(start_sec * (1 - i / steps))
        ti = t0 + (t1 - t0) * i / steps
        tn = t0 + (t1 - t0) * (i + 1) / steps if i < steps else None
        out.append({"kind": "timer" if i == 0 else "timerx", "t": ti, "until": tn, "text": f"{sec // 60}:{sec % 60:02d}",
                    "y": y, "x": x, "size": size, "color": color})
    return out

def ticking_list(t0, dt, title, items, pos, width, size):
    """항목이 하나씩 체크되는 메모지. 첫 장만 팝, 이후는 제자리에서 체크만 바뀜."""
    out = []
    n = len(items)
    for k in range(n + 1):
        ti = t0 + dt * k
        tn = t0 + dt * (k + 1) if k < n else None
        out.append({"kind": "checklist", "t": ti, "until": tn, "pos": pos, "width": width, "title": title, "size": size,
                    "items": [(it, j < k) for j, it in enumerate(items)], "static": k > 0})
    return out

MOM = ["빨래 개기", "장보기 주문", "예방접종 예약", "어린이집 서류", "이유식 재료", "택배 반품", "분리수거", "홈캠 확인"]

EP = {
    "work": "/home/claude/toon/ep16/anim",
    "mood": "cute",
    "cover": "/home/claude/toon/ep16/anim/00.png",
    "cover_dur": 1.5,
    "bgm_vol": 0.04,
    "segs": [
        {"clip": f"{C}/pE_hold.mp4", "start": 0.0, "dur": 4.38, "narr": "", "zoom": Z,
         "els": [{"kind": "hook", "t": 0.0, "text": "똑같이 5분 쉬었는데\n왜 나만 더 피곤해?", "y": 1300, "size": 78}]},
        {"clip": f"{C}/pB_still.mp4", "start": 0.0, "dur": 4.01, "narr": "토요일 오후 2시, 쌍둥이 낮잠 성공.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "pos": (330, 450), "text": "우리 딱 5분만 쉬자~", "tail": (290, 580), "size": 42},
                 {"kind": "timer", "t": 1.2, "text": "5:00", "y": 1540}]},
        {"clip": f"{C}/pC_veo.mp4", "start": 0.0, "dur": 4.21, "narr": "아빠의 5분.", "zoom": Z,
         "els": countdown(0.3, 3.9, 1540) + [
                 {"kind": "checklist", "t": 0.5, "pos": (610, 400), "width": 420, "title": "아빠의 할 일", "size": 38,
                  "items": [("눕기", True), ("폰 보기", True), ("더 눕기", True)]},
                 {"kind": "bubble", "t": 0.7, "pos": (330, 440), "text": "아~ 이게 행복이지~", "tail": (260, 590), "size": 42}]},
        {"clip": f"{C}/pD_fast2.mp4", "start": 0.0, "dur": 5.21, "narr": "엄마의 5분.", "zoom": Z,
         "els": countdown(0.3, 4.6, 1470, size=70) + ticking_list(0.35, 0.5, "엄마의 할 일", MOM, (36, 300), 420, 31) + [
                 {"kind": "bubble", "t": 0.9, "pos": (800, 430), "text": "(쉬는 중…\n쉬는 중이야…)", "tail": (680, 560), "size": 38, "dashed": True},
                 {"kind": "sfx", "t": 0.3, "pos": (800, 1330), "text": "빨리감기 ×2", "size": 44},
                 {"kind": "punch", "t": 4.7, "text": "앉아 있다고 쉬는 게 아니다.", "y": 1710}],
         "sounds": [(0.35 + 0.5 * k, "pop") for k in range(1, 9)]},
        {"clip": f"{C}/pE_veo.mp4", "start": 0.0, "dur": 2.95, "narr": "정확히 5분 뒤.", "zoom": Z,
         "els": [{"kind": "timer", "t": 0.05, "text": "0:00", "y": 1560},
                 {"kind": "bubble", "t": 0.15, "pos": (330, 440), "text": "아~ 푹 쉬었다!\n여보도 좀 쉬었어?", "tail": (250, 570), "size": 40},
                 {"kind": "bubble", "t": 1.0, "pos": (790, 720), "text": "…응, 쉬었지.", "tail": (760, 560), "size": 40},
                 {"kind": "sfx", "t": 1.7, "pos": (820, 470), "text": "마마~!", "size": 64}]},
        {"clip": f"{C}/pF_twist.mp4", "start": 0.0, "dur": 7.6, "narr": "그날 밤.", "zoom": Z,
         "els": [{"kind": "bubble", "t": 0.3, "until": 3.3, "pos": (330, 430), "text": "이번엔 진짜\n푹 쉬어.", "tail": (330, 600), "size": 38},
                 {"kind": "sfx", "t": 2.7, "until": 4.4, "pos": (850, 470), "text": "쿨…", "size": 60},
                 {"kind": "bubble", "t": 3.4, "pos": (330, 430), "text": "알람 5분 맞춰놨어~\n딱 5분만 자!", "tail": (330, 600), "size": 38},
                 {"kind": "timer", "t": 3.9, "text": "5:00", "y": 1420},
                 {"kind": "sfx", "t": 4.6, "pos": (840, 450), "text": "번쩍!!", "size": 86},
                 {"kind": "punch", "t": 5.3, "text": "엄마한테 '5분만'은… 이제 공포다.", "y": 1710}]},
    ],
}
OUT = "/home/claude/toon/ep16/anim/oneulmom_16_fun_timed.mp4"
