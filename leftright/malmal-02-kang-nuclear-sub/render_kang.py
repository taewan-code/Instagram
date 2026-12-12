import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render4 as R
from render4 import *
import render7 as R7
DUR = 30.4
R.DUR = DUR; R7.DUR = DUR
LABEL = "좌우통역 · 그 장면"
HANDLE = "@leftright.translator · 강금실 핵잠수함 답변"; ASOF = "2026.12.11 청문회"
def ch(im, TT):
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 12), fill=(0, 0, 0)); d.rectangle((0, 0, int(W * min(TT, DUR) / DUR), 12), fill=YEL)
    f = font(FBO, 34); tw = d.textlength(LABEL, font=f)
    d.rounded_rectangle((CX - tw / 2 - 24, 222, CX + tw / 2 + 24, 280), 29, outline=WHITE, width=3)
    T(d, (CX, 251), LABEL, f, WHITE)
    T(d, (950, 251), ASOF, font(FBO, 24), YEL, anchor="rm")
    T(d, (CX, H - 330), HANDLE, font(FBO, 28), (235, 235, 235), stroke=3)
    return im
slide = R7.slide_layer

def s_hook(t, TT):
    im = bg(); d = ImageDraw.Draw(im)
    k = ease(t / 0.25); out = ease((t - 0.25) / 0.25); pw = int(W / 2 * k * (1 - out))
    if pw > 0: d.rectangle((0, 0, pw, H), fill=BLUE); d.rectangle((W - pw, 0, W, H), fill=RED)
    slide(im, lambda L, dl: emo(L, "🕵️", CX, 600, 190), t, "right", delay=0.05)
    s1 = "강금실 국정원장 후보자에게"
    slide(im, lambda L, dl: T(dl, (CX, 850), s1, fit(dl, s1, FS, 84, 880), WHITE, stroke=6), t, "left", delay=0.12)
    slide(im, lambda L, dl: T(dl, (CX, 1010), "중국 핵잠수함", font(FS, 108), YEL, stroke=6), t, "right", delay=0.2)
    slide(im, lambda L, dl: T(dl, (CX, 1170), "있냐고 물었더니?!", font(FS, 100), YEL, stroke=6), t, "left", delay=0.28)
    if t > 0.3: bubbles(im, CX, 1420, 75 * popk(t - 0.3, 0.2), tilt=10 * math.sin(t * 5))
    return ch(im, TT)

A1 = 0.25; A1E = A1 + 3.54; A2 = A1E + 0.7; A2E = A2 + 1.96
STAMP_AT = A2E + 0.1
BUB = [  # (who, col, lines, is_answer, speak_from, speak_to, side)
    ("국민의힘 한기호 의원", RED, ["“중국은 핵잠수함이", "있느냐 없느냐”"], False, None, None, "left"),
    ("강금실 국정원장 후보자", BLUE, ["“제가 지금 답변 드리기", "곤란해서 죄송하다”"], True, A1, A1E, "right"),
    ("한기호 의원", RED, ["“있다. 중국을 잘 아신다면서", "어쩜 모르냐”"], False, None, None, "left"),
    ("강금실 후보자", BLUE, ["“경제 쪽을 했기 때문에”"], True, A2, A2E, "right"),
]
def s_scene(t, TT):
    im = bg(); d = ImageDraw.Draw(im)
    T(d, (CX, 345), "12/11 국정원장 인사청문회", font(FBO, 40), LIGHT)
    T(d, (CX, 400), "재연 · 대사는 보도된 실제 발언", font(FBO, 28), GREY)
    y = 490
    for i, (who, col, lines, ans, a, b, side) in enumerate(BUB):
        bh = 84 + 66 * len(lines)
        on = ans and a is not None and t >= a
        def dr(L, dl, y=y, who=who, col=col, lines=lines, ans=ans, on=on, side=side, bh=bh):
            x0, x1 = (80, 900) if side == "left" else (140, 960)
            chip(dl, x0 + 10 if side == "left" else x1 - 10, y, who, col, 28, anchor_right=(side != "left"))
            by = y + 38
            oc = YEL if on else col
            dl.rounded_rectangle((x0, by, x1, by + bh - 40), 30, fill=(46, 46, 52), outline=oc, width=5)
            tx = x0 + 60 if side == "left" else x1 - 60
            dl.polygon([(tx - 16, by + bh - 42), (tx + (-32 if side == "left" else 32), by + bh - 10), (tx + 16, by + bh - 42)], fill=oc)
            sz = min(fit(dl, l, FS, 56 if ans else 48, x1 - x0 - 80).size for l in lines)
            mid = by + (bh - 40) / 2
            for j, l in enumerate(lines):
                dl.text(((x0 + x1) / 2, mid + (j - (len(lines) - 1) / 2) * sz * 1.3), l, font=font(FS, sz),
                        fill=(WHITE if ans else LIGHT), anchor="mm")
        slide(im, dr, t, side, delay=0.03 + i * 0.06)
        y += bh + 26
    k = popk(t - STAMP_AT, 0.2)
    if k > 0:
        L = Image.new("RGBA", (440, 136), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
        dl.rounded_rectangle((10, 10, 430, 126), 26, outline=RED + (255,), width=10, fill=(30, 30, 34, 235))
        dl.text((220, 68), "답 못 함!", font=font(FB, 74), fill=RED_T + (255,), anchor="mm")
        L = L.rotate(8, expand=True, resample=Image.BICUBIC)
        L = L.resize((max(1, int(L.size[0] * k)), max(1, int(L.size[1] * k))))
        im.paste(L, (int(CX - L.size[0] / 2), int(1430 - L.size[1] / 2)), L)
    return ch(im, TT)

ROWS = [("🚢", "전략핵잠수함 (094형)", "탄도미사일을 싣고 다님", WHITE),
        ("⚓", "공격핵잠수함 (093형)", "계속 늘리는 중", WHITE),
        ("💼", "강 후보자 이력", "중국 지방정부 특별고문", YEL)]
def s_fact(t, TT):
    im = bg(); d = ImageDraw.Draw(im)
    slide(im, lambda L, dl: T(dl, (CX, 390), "정답은", font(FS, 64), WHITE, stroke=4), t, "left", delay=0.0)
    slide(im, lambda L, dl: T(dl, (CX, 520), "“있다!”", font(FS, 150), YEL, stroke=8), t, "right", delay=0.06)
    T(d, (CX, 650), "중국은 핵잠수함 보유국", font(FB, 52), WHITE)
    for i, (e, a, b, col) in enumerate(ROWS):
        def dr(L, dl, i=i, e=e, a=a, b=b, col=col):
            y = 740 + i * 235
            dl.rounded_rectangle((80, y, 960, y + 200), 28, fill=CARD + (255,), outline=(YEL + (255,)) if col == YEL else None, width=4)
            emo(L, e, 175, y + 100, 100)
            dl.text((260, y + 70), a, font=fit(dl, a, FB, 50, 670), fill=col, anchor="lm")
            dl.text((260, y + 140), b, font=fit(dl, b, FBO, 40, 670), fill=LIGHT, anchor="lm")
        slide(im, dr, t, "left" if i % 2 == 0 else "right", delay=0.15 + i * 0.08)
    s = "출처: IISS·미 해군정보국(세계일보 12/2), SBS·뉴스핌 12/11"
    T(d, (CX, 1478), s, fit(d, s, FBO, 30, 860), GREY)
    return ch(im, TT)

CARDS = [("국민의힘 박성훈 수석대변인 · 12/12", RED, ["“경계의 대상이 될 상대의 국방 전력조차", "모르는 사람이 국정원장이 되겠다는 것”"], "left"),
         ("민주당 백혜련 의원 · 12/11 청문회", BLUE, ["“평생을 법조인으로 살아오신 후보자께서는", "국정원의 다양한 업무에 빨리 적응할 것”"], "right"),
         ("민주당 한병도 의원 · 중국 고문 이력에", BLUE, ["“고문을 했던 시기는", "한중 교류가 아주 확대되던 시기”"], "left")]
def s_after(t, TT):
    im = bg(); d = ImageDraw.Draw(im)
    T(d, (CX, 380), "그 뒤 오간 말", font(FS, 72), WHITE, stroke=4)
    for i, (who, col, lines, frm) in enumerate(CARDS):
        def dr(L, dl, i=i, who=who, col=col, lines=lines):
            y0 = 480 + i * 300
            dl.rounded_rectangle((80, y0, 960, y0 + 260), 32, fill=CARD + (255,), outline=col + (255,), width=6)
            chip(dl, 110, y0 + 52, who, col, 28)
            sz = min(fit(dl, l, FS, 50, 800).size for l in lines)
            for j, l in enumerate(lines):
                dl.text((CX, y0 + 160 + (j - 0.5) * sz * 1.35), l, font=font(FS, sz), fill=WHITE, anchor="mm")
        slide(im, dr, t, frm, delay=i * 0.07)
    s = "국민의힘은 12/12 지명 철회 요구 · 임명 여부는 아직"
    T(d, (CX, 1440), s, fit(d, s, FBO, 36, 860), YEL)
    return ch(im, TT)

def s_end(t, TT):
    im = bg(); d = ImageDraw.Draw(im)
    T(d, (CX, 420), "중국 핵잠수함도 모르는", font(FS, 68), WHITE, stroke=4)
    T(d, (CX, 530), "국정원장 후보자?", font(FS, 76), YEL, stroke=4)
    for i, (n, s, frm) in enumerate([("1", "배우면 된다", "left"), ("2", "자격 미달이다", "right")]):
        def dr(L, dl, i=i, n=n, s=s):
            y = 740 + i * 190
            dl.rounded_rectangle((80, y - 70, 960, y + 70), 30, fill=(44, 44, 50, 255))
            dl.ellipse((112, y - 40, 192, y + 40), fill=YEL + (255,)); T(dl, (152, y), n, font(FB, 48), (20, 20, 20))
            T(dl, (230, y), s, fit(dl, s, FB, 56, 700), WHITE, anchor="lm")
        slide(im, dr, t, frm, delay=i * 0.08)
    T(d, (CX, 1150), "댓글로 번호!", font(FB, 70), YEL, stroke=6)
    bubbles(im, CX, 1420, 105, tilt=10 * math.sin(t * 5))
    return ch(im, TT)

S1 = 3.45; S2 = round(S1 + STAMP_AT + 1.25, 2); S3 = S2 + 8.1; S4 = S3 + 7.0
SCENES = [(0.0, S1, s_hook), (S1, S2, s_scene), (S2, S3, s_fact), (S3, S4, s_after), (S4, DUR, s_end)]
SFX = [("boom", 0.0), ("sweep", 0.12), ("sweep", S1), ("reveal", S1 + STAMP_AT), ("sweep", S2), ("sweep", S3), ("ding", S4)]
VOICE = [("hook", 0.0), ("a1", S1 + A1), ("a2", S1 + A2), ("fact", S2 + 0.1), ("after", S3 + 0.1), ("end", S4 + 0.1)]
TR = 0.2
def frame(TT):
    for idx, (a, b, fn) in enumerate(SCENES):
        if a <= TT < b or (idx == len(SCENES) - 1 and TT >= a):
            cur = fn(TT - a, TT)
            if idx > 0 and TT - a < TR:
                pa, pb, pfn = SCENES[idx - 1]
                return R7.wipe(pfn(pb - pa - 0.01, TT), cur, ease((TT - a) / TR))
            return cur

if __name__ == "__main__":
    OUT = "outk"; os.makedirs(OUT, exist_ok=True)
    print("scenes", SCENES[1][0], S2, S3, S4, DUR)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ts = [0.2, 1.0, S1 + 1.0, S1 + STAMP_AT + 0.6, S2 + 1.5, S2 + 6, S3 + 2, S4 + 1.5, DUR - 0.3]
        ims = [frame(x) for x in ts]
        sheet = Image.new("RGB", (len(ims) * 290, 512), (255, 255, 255))
        for i, im in enumerate(ims): sheet.paste(im.resize((288, 512)), (i * 290, 0))
        sheet.save(f"{OUT}/stills.png"); frame(1.0).convert("RGB").save(f"{OUT}/cover.jpg", quality=92); print("stills ok"); sys.exit()
    import wave as wv
    tmp = f"{OUT}/_sfx.wav"; audio(tmp, SFX, DUR, S4)
    with wv.open(tmp) as w: base = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32767
    out = base * 0.3
    for name, at in VOICE:
        with wv.open(f"vk/{name}_f.wav") as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32767
        i0 = int(at * SR); v = v[: len(out) - i0]; out[i0:i0 + len(v)] += v * 0.9
    out = out / max(1e-6, np.abs(out).max()) * 0.85
    wav = f"{OUT}/_a.wav"
    with wv.open(wav, "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    o = f"{OUT}/leftright_scene_kang_nuclear_sub.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.6:level=false:attack=1:release=20",
           "-shortest", "-movflags", "+faststart", o]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); os.remove(wav); print("video ok")
