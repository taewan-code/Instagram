"""오늘맘 모션 코믹 릴스 엔진.

웹툰 컷(raw*.png 928x1152)을 1080x1920 릴스로 만든다.
- 컷 그림: 천천히 줌인(켄 번스), 흔들림, 번쩍임
- 말풍선·효과음: 통통 튀며 등장(easeOutBack), 펀치 박스는 옆에서 밀려 들어옴
- 컷 사이: 휙 넘기기(whip)
- 소리: 직접 합성한 오르골 배경음 + 뿅/휙/쾅/띵 효과음 (저작권 걱정 없음)

사용: python3 motion.py <에피소드 설정 .py>
설정 파일은 EP 딕셔너리를 정의한다(ep06_reel.py 참고).
"""
import math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
PX, PW, TOP, PH = 60, 960, 370, 1130          # 릴스 화면에서 컷 위치
S = PW / 928
CROP = round(1152 - PH / S)                    # 원본 위쪽 잘라낼 양(웹툰 페이지와 같음)
INK, GRAY = (20, 20, 20), (150, 150, 150)
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"


def font(size, black=False):
    return ImageFont.truetype(FK if black else FB, size, index=1)


def at(x, y):
    """원본 그림 좌표 → 컷 안 좌표."""
    return x * S, (y - CROP) * S


# ---------- 말풍선 그리기 (웹툰 compose.py와 같은 모양) ----------
def _dash_path(d, pts, dash=20, gap=12, width=4):
    """닫힌 경로를 점선으로."""
    pts = list(pts) + [pts[0]]
    on, left = True, dash
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0); pos = 0.0
        while seg - pos > 1e-6:
            step = min(left, seg - pos)
            a, b = pos / seg, (pos + step) / seg
            if on:
                d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=INK, width=width)
            pos += step; left -= step
            if left <= 1e-6:
                on = not on; left = dash if on else gap


def draw_bubble(d, pos, text, tail=None, size=44, dashed=False, shout=False):
    """말풍선 + 꼬리를 한 덩어리 외곽선으로 그린다(꼬리 밑동에 선이 생기지 않게)."""
    cx, cy = pos
    f = font(size, shout)
    lines = text.split("\n")
    lh = size * 1.28
    tw = max(d.textlength(l, font=f) for l in lines)
    th = len(lines) * lh
    rx, ry = tw / 2 + 54, th / 2 + 40
    N = 140
    def rad(t, k):
        if not shout:
            return rx, ry
        sp = (k % 2 == 0)
        return rx * (1.14 if sp else 0.97), ry * (1.26 if sp else 1.02)
    if shout:
        ts = [k / 28 * 2 * math.pi for k in range(28)]
    else:
        ts = [k / N * 2 * math.pi for k in range(N)]
    pts = []
    if tail:
        tx, ty = tail
        t0 = math.atan2((ty - cy) / ry, (tx - cx) / rx)
        half = max(0.16, min(0.32, 26 / max(rx, ry) * 1.6))
        def dist(t):
            x = (t - t0 + math.pi) % (2 * math.pi) - math.pi
            return abs(x)
        # 꼬리 밑동 두 점(타원 위)
        bL = (cx + rx * math.cos(t0 - half), cy + ry * math.sin(t0 - half))
        bR = (cx + rx * math.cos(t0 + half), cy + ry * math.sin(t0 + half))
        order = sorted(range(len(ts)), key=lambda i: (ts[i] - (t0 + half)) % (2 * math.pi))
        pts.append(bR)
        for i in order:
            if dist(ts[i]) <= half:
                continue
            a, b = rad(ts[i], i)
            pts.append((cx + a * math.cos(ts[i]), cy + b * math.sin(ts[i])))
        pts.append(bL)
        pts.append((tx, ty))
    else:
        for i, t in enumerate(ts):
            a, b = rad(t, i)
            pts.append((cx + a * math.cos(t), cy + b * math.sin(t)))
    if dashed:
        d.polygon(pts, fill="white")
        _dash_path(d, pts, width=4)
    else:
        d.polygon(pts, fill="white", outline=INK, width=5)
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f)
        d.text((cx - w / 2, cy - th / 2 + i * lh), l, font=f, fill=INK)


def sprite(kind, **kw):
    """요소 하나를 투명 레이어에 그려서 (이미지, 중심 좌표) 반환."""
    lay = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if kind == "bubble":
        draw_bubble(d, at(*kw["pos"]), kw["text"], tail=at(*kw["tail"]) if kw.get("tail") else None,
                    size=kw.get("size", 44), dashed=kw.get("dashed", False), shout=kw.get("shout", False))
    elif kind == "sfx":
        f = font(kw.get("size", 46), True)
        d.text(at(*kw["pos"]), kw["text"], font=f, fill=INK, stroke_width=7, stroke_fill="white")
    elif kind == "punch":
        size = kw.get("size", 38)
        f = font(size, True)
        w = d.textlength(kw["text"], font=f)
        x0, y1 = 24, PH - 24
        d.rectangle((x0, y1 - size - 34, x0 + w + 44, y1), fill=INK)
        d.text((x0 + 22, y1 - size - 22), kw["text"], font=f, fill="white")
    bb = lay.getbbox()
    spr = lay.crop(bb)
    return spr, ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)


# ---------- 움직임 곡선 ----------
def ease_out_back(x):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease_out(x):
    return 1 - (1 - x) ** 3


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


# ---------- 프레임 만들기 ----------
class Panel:
    def __init__(self, ep_dir, p):
        self.p = p
        self.dur = p["dur"]
        self.art = Image.open(f"{ep_dir}/raw{p['n']}.png").convert("RGB").crop((0, CROP, 928, 1152))
        self.els = []
        for e in p.get("els", []):
            e = dict(e)
            kind, t = e.pop("kind"), e.pop("t")
            spr, c = sprite(kind, **e)
            self.els.append((kind, t, spr, c))

    def layer(self, t):
        """컷 하나(그림 + 지금까지 등장한 요소) 960x1130."""
        p = self.p
        z0, z1 = p.get("zoom", (1.0, 1.035))
        fx, fy = p.get("focus", (464, 600))
        z = z0 + (z1 - z0) * ease_out(clamp(t / self.dur))
        aw, ah = self.art.size
        cw, ch = aw / z, ah / z
        fx, fy = fx, fy - CROP
        x0 = clamp(fx - cw / 2, 0, aw - cw)
        y0 = clamp(fy - ch / 2, 0, ah - ch)
        img = self.art.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((PW, PH), Image.BICUBIC).convert("RGBA")
        # 번쩍임(문 벌컥 등)
        fl = p.get("flash")
        if fl and fl[0] <= t < fl[0] + fl[1]:
            a = int(255 * 0.85 * (1 - (t - fl[0]) / fl[1]))
            img = Image.alpha_composite(img, Image.new("RGBA", (PW, PH), (255, 250, 230, a)))
        for kind, te, spr, (cx, cy) in self.els:
            if t < te:
                continue
            k = clamp((t - te) / 0.28)
            if kind == "punch":
                off = int((1 - ease_out(k)) * -(spr.width + 40))
                tmp = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
                tmp.paste(spr, (int(cx - spr.width / 2) + off, int(cy - spr.height / 2)))
                img = Image.alpha_composite(img, tmp)
                continue
            sc = max(0.05, ease_out_back(k))
            sw, sh = max(1, int(spr.width * sc)), max(1, int(spr.height * sc))
            s2 = spr.resize((sw, sh), Image.BICUBIC)
            if k < 1:
                al = s2.getchannel("A").point(lambda v: int(v * min(1, k * 2.5)))
                s2.putalpha(al)
            dx = dy = 0
            if kind == "sfx" and t - te < 0.6:     # 효과음 글자는 살짝 떨림
                dx, dy = random.randint(-4, 4), random.randint(-4, 4)
            lx, ly = int(cx - sw / 2 + dx), int(cy - sh / 2 + dy)
            tmp = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
            tmp.paste(s2, (lx, ly))
            img = Image.alpha_composite(img, tmp)
        return img

    def shake(self, t):
        sh = self.p.get("shake")
        if not sh or not (sh[0] <= t < sh[1]):
            return 0, 0
        a = sh[2] * (1 - (t - sh[0]) / (sh[1] - sh[0]))
        return int(random.uniform(-a, a)), int(random.uniform(-a, a))


def frame_panel(ep, idx, panel, t):
    can = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(can)
    # 진행 표시
    n = len(ep["panels"])
    seg = (W - 120 - 8 * (n - 1)) / n
    for i in range(n):
        x = 60 + i * (seg + 8)
        d.rounded_rectangle((x, 326, x + seg, 334), radius=4, fill=INK if i <= idx else (220, 220, 220))
    # 내레이션(살짝 내려오며 나타남)
    k = ease_out(clamp(t / 0.3))
    nf = font(60, True)
    narr = panel.p["narr"]
    txt = Image.new("RGBA", (W, 110), (0, 0, 0, 0))
    ImageDraw.Draw(txt).text((PX, 10), narr, font=nf, fill=INK + (int(255 * k),))
    can.paste(txt, (0, int(210 - 20 * (1 - k))), txt)
    # 컷
    lay = panel.layer(t)
    sx, sy = panel.shake(t)
    can.paste(lay, (PX + sx, TOP + sy), lay)
    d.rectangle((PX - 3 + sx, TOP - 3 + sy, PX + PW + 2 + sx, TOP + PH + 2 + sy), outline=INK, width=6)
    tf = font(26, True)
    tg = "@oneulmom.toon"
    d.text((PX + PW - d.textlength(tg, font=tf), TOP + PH + 16), tg, font=tf, fill=GRAY)
    return can


def frame_cover(ep, t, dur):
    cov = Image.open(ep["cover"]).convert("RGB")
    z = 1.0 + 0.03 * ease_out(clamp(t / dur))
    cw, ch = int(1080 / z), int(1350 / z)
    x0, y0 = (1080 - cw) // 2, (1350 - ch) // 2
    c = cov.crop((x0, y0, x0 + cw, y0 + ch)).resize((1080, 1350), Image.BICUBIC)
    can = Image.new("RGB", (W, H), "white")
    can.paste(c, (0, 285))
    return can


# ---------- 소리 ----------
SR = 44100


def tone(freq, dur, vol=0.3, decay=6.0, harm=(1, 0.3, 0.1)):
    t = np.arange(int(SR * dur)) / SR
    y = sum(a * np.sin(2 * np.pi * freq * (i + 1) * t) for i, a in enumerate(harm))
    return vol * y * np.exp(-decay * t)


def sfx_pop():
    t = np.arange(int(SR * 0.09)) / SR
    f = 700 + 900 * t / 0.09
    return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-30 * t)


def sfx_whoosh():
    n = int(SR * 0.22)
    noise = np.random.randn(n)
    k = np.ones(40) / 40
    sm = np.convolve(noise, k, mode="same")
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return 0.5 * sm * env


def sfx_bang():
    n = int(SR * 0.45)
    t = np.arange(n) / SR
    low = np.sin(2 * np.pi * 70 * t) * np.exp(-9 * t)
    noise = np.convolve(np.random.randn(n), np.ones(12) / 12, mode="same") * np.exp(-18 * t)
    return 0.8 * low + 0.6 * noise


def sfx_ding():
    a = tone(1318.5, 0.6, 0.22, 5)
    b = np.pad(tone(1760, 0.5, 0.18, 6), (int(SR * 0.08), 0))
    b = np.pad(b, (0, max(0, len(a) - len(b))))[: len(a)]
    return a + b


def sfx_giggle():
    out = np.zeros(int(SR * 0.6))
    for i, f in enumerate([880, 988, 880, 1047, 988]):
        s = tone(f, 0.1, 0.16, 25)
        st = int(SR * 0.11 * i)
        out[st:st + len(s)] += s
    return out


def bgm(total, tempo=96, vol=0.07, mood="cute"):
    """직접 만든 오르골 반주(오리지널 패턴)."""
    out = np.zeros(int(SR * (total + 1)))
    beat = 60 / tempo / 2
    # C장조 펜타토닉 위주의 오리지널 진행
    prog = [[523.3, 659.3, 784.0, 659.3], [440.0, 523.3, 659.3, 523.3],
            [349.2, 440.0, 523.3, 440.0], [392.0, 493.9, 587.3, 493.9]]
    if mood == "night":
        prog = [[392.0, 523.3, 659.3, 523.3], [349.2, 440.0, 523.3, 440.0],
                [329.6, 392.0, 523.3, 392.0], [293.7, 392.0, 493.9, 392.0]]
    i = 0
    t = 0.0
    while t < total:
        ch = prog[(i // 8) % len(prog)]
        f = ch[i % 4] * (2 if (i // 4) % 2 else 1)
        s = tone(f, 0.9, vol, 4.5, (1, 0.25, 0.08))
        st = int(SR * t)
        out[st:st + len(s)] += s[: len(out) - st]
        if i % 8 == 0:                                  # 낮은 베이스
            b = tone(ch[0] / 2, 1.6, vol * 0.8, 2.0, (1, 0.1))
            out[st:st + len(b)] += b[: len(out) - st]
        i += 1
        t += beat
    fade = int(SR * 0.8)
    out[int(SR * total) - fade:int(SR * total)] *= np.linspace(1, 0, fade)
    return out[: int(SR * total)]


SFX = {"pop": sfx_pop, "whoosh": sfx_whoosh, "bang": sfx_bang, "ding": sfx_ding, "giggle": sfx_giggle}


# ---------- 조립 ----------
def build(ep, out_mp4):
    random.seed(7)
    np.random.seed(7)
    ep_dir = ep["dir"]
    panels = [Panel(ep_dir, p) for p in ep["panels"]]
    cover_dur = ep.get("cover_dur", 1.8)
    TR = 0.22
    segs = [("cover", None, cover_dur)] + [("panel", i, p.dur) for i, p in enumerate(panels)]
    total = sum(s[2] for s in segs)
    frames_dir = f"{ep_dir}/_frames"
    os.makedirs(frames_dir, exist_ok=True)
    for f in os.listdir(frames_dir):
        os.remove(os.path.join(frames_dir, f))

    events = []
    t0 = 0.0
    for kind, i, dur in segs:
        if kind == "panel":
            events.append((t0, "whoosh"))
            p = panels[i]
            for k, te, _, _ in p.els:
                events.append((t0 + te, {"punch": "ding"}.get(k, "pop")))
            for ev in p.p.get("sounds", []):
                events.append((t0 + ev[0], ev[1]))
        t0 += dur

    def render(kind, i, t):
        if kind == "cover":
            return frame_cover(ep, t, cover_dur)
        return frame_panel(ep, i, panels[i], t)

    fi = 0
    prev_last = None
    for kind, i, dur in segs:
        nf = int(round(dur * FPS))
        for j in range(nf):
            t = j / FPS
            fr = render(kind, i, t)
            if prev_last is not None and t < TR:       # 휙 넘기기
                k = ease_out(t / TR)
                off = int(W * (1 - k))
                comp = Image.new("RGB", (W, H), "white")
                comp.paste(prev_last, (off - W, 0))
                comp.paste(fr, (off, 0))
                fr = comp
            fr.save(f"{frames_dir}/{fi:05d}.jpg", quality=92)
            fi += 1
        prev_last = render(kind, i, dur - 1 / FPS)
    # 마지막 장면 0.6초 더 멈춤
    for j in range(int(0.6 * FPS)):
        prev_last.save(f"{frames_dir}/{fi:05d}.jpg", quality=92)
        fi += 1
    total = fi / FPS

    audio = bgm(total, mood=ep.get("mood", "cute"))
    for te, name in events:
        s = SFX[name]()
        st = int(SR * te)
        if st >= len(audio):
            continue
        audio[st:st + len(s)] += s[: len(audio) - st]
    audio = audio / max(1e-6, np.abs(audio).max()) * 0.85
    wav = f"{ep_dir}/_audio.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((audio * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{frames_dir}/%05d.jpg",
                    "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_mp4], check=True)
    return total


if __name__ == "__main__":
    ns = {}
    exec(open(sys.argv[1]).read(), ns)
    ep = ns["EP"]
    out = ns.get("OUT", f"{ep['dir']}/reel.mp4")
    print("길이", round(build(ep, out), 2), "초 →", out)
