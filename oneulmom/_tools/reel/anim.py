"""오늘맘 애니메이션 릴스 조립기.

제미나이(Veo)로 만든 컷별 애니메이션 클립(720x1280)을 1080x1920 릴스로 잇고,
그 위에 내레이션·말풍선(통통 팝업)·효과음 글자·펀치 박스·컷 전환·효과음을 얹는다.
클립 원래 소리(Veo가 만든 소리)는 살리고, 효과음과 배경음을 섞는다.

사용: python3 anim.py <설정 .py>   (설정은 EP 딕셔너리, ep06_anim.py 참고)
"""
import os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import motion as M

W, H, FPS, SR = 1080, 1920, 30, 44100


def clip_frames(path, start, dur):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", path,
           "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    arr = np.frombuffer(raw, np.uint8)[: n * W * H * 3].reshape(n, H, W, 3)
    return [Image.fromarray(a) for a in arr]


def lullaby(dur, vol=0.07):
    """브람스 자장가(1868, 퍼블릭 도메인) 첫 소절을 오르골 소리로 합성."""
    N = {"D4": 293.7, "E4": 329.6, "F4": 349.2, "G4": 392.0, "A4": 440.0, "B4": 493.9, "C5": 523.3}
    mel = [("E4",1),("E4",1),("G4",3),("E4",1),("E4",1),("G4",3),("E4",1),("G4",1),("C5",2),("B4",3),("A4",1),("A4",2),("G4",2),
           ("D4",1),("E4",1),("F4",2),("D4",2),("D4",1),("E4",1),("F4",3)]
    e = 0.2
    out = np.zeros(int(SR * (dur + 1)), np.float32)
    t = 0.0
    for n, k in mel:
        if t >= dur: break
        y = M.tone(N[n] * 2, k * e + 0.6, vol, 3.5, (1, 0.25, 0.08))
        y2 = M.tone(N[n], k * e + 0.4, vol * 0.35, 4)
        y[: len(y2)] += y2
        st = int(SR * t); out[st:st + len(y)] += y[: len(out) - st]
        t += k * e
    fade = np.ones(len(out)); fl = int(SR * 0.4); end = int(SR * dur)
    fade[end - fl:end] = np.linspace(1, 0, fl); fade[end:] = 0
    return (out * fade)[: int(SR * dur)]


def clip_audio(path, start, dur):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", path,
           "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    out = np.zeros(int(SR * dur), np.float32)
    out[: min(len(a), len(out))] = a[: len(out)]
    return out


def sprite_full(kind, **kw):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if kind == "bubble":
        M.draw_bubble(d, kw["pos"], kw["text"], tail=kw.get("tail"), size=kw.get("size", 52),
                      dashed=kw.get("dashed", False), shout=kw.get("shout", False))
    elif kind == "sfx":
        d.text(kw["pos"], kw["text"], font=M.font(kw.get("size", 64), True), fill=M.INK, stroke_width=9, stroke_fill="white")
    elif kind in ("timer", "timerx"):
        # 스톱워치 알약: 원형 시계 아이콘 + 큰 숫자 (kw: text "4:59", y, x(center), color)
        size = kw.get("size", 92)
        f = M.font(size, True)
        tw = d.textlength(kw["text"], font=f)
        icon = int(size * 0.9)
        bw = int(icon + 36 + tw + 70)
        cx = kw.get("x", W // 2)
        x0 = cx - bw // 2
        y0 = kw.get("y", 420)
        bh = int(size * 1.45)
        col = kw.get("color", (255, 92, 122))
        d.rounded_rectangle((x0 + 6, y0 + 8, x0 + bw + 6, y0 + bh + 8), radius=bh // 2, fill=(0, 0, 0, 60))
        d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=bh // 2, fill="white", outline=M.INK, width=6)
        ix, iy = x0 + 34, y0 + (bh - icon) // 2
        d.ellipse((ix, iy + 6, ix + icon, iy + icon + 6), fill=col, outline=M.INK, width=5)
        d.rectangle((ix + icon // 2 - 7, iy - 8, ix + icon // 2 + 7, iy + 8), fill=M.INK)
        c = (ix + icon // 2, iy + icon // 2 + 6)
        d.line((c, (c[0], c[1] - icon // 3)), fill="white", width=7)
        d.line((c, (c[0] + icon // 4, c[1])), fill="white", width=7)
        d.text((ix + icon + 30, y0 + (bh - size) // 2 - size * 0.12), kw["text"], font=f, fill=M.INK)
    elif kind == "checklist":
        # 메모지 체크리스트 (kw: items [(text, checked)], pos (x0,y0), width, title)
        size = kw.get("size", 40)
        f = M.font(size, True)
        x0, y0 = kw["pos"]
        bw = kw.get("width", 560)
        items = kw["items"]
        lh = int(size * 1.6)
        th = int(size * 1.5) if kw.get("title") else 0
        bh = 40 + th + lh * len(items) + 20
        d.rounded_rectangle((x0 + 6, y0 + 8, x0 + bw + 6, y0 + bh + 8), radius=22, fill=(0, 0, 0, 60))
        d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=22, fill=(255, 247, 196), outline=M.INK, width=5)
        y = y0 + 26
        if kw.get("title"):
            d.text((x0 + 30, y), kw["title"], font=f, fill=(255, 92, 122))
            y += th
        for text, chk in items:
            b = size - 4
            d.rounded_rectangle((x0 + 30, y + 6, x0 + 30 + b, y + 6 + b), radius=6, fill="white", outline=M.INK, width=4)
            if chk:
                d.line(((x0 + 36, y + 6 + b // 2), (x0 + 30 + b // 2, y + b), (x0 + 30 + b + 6, y - 2)), fill=(40, 170, 90), width=7)
            d.text((x0 + 30 + b + 18, y), text, font=f, fill=M.INK)
            y += lh
    elif kind == "hook":
        size = kw.get("size", 96)
        f = M.font(size, True)
        y = kw.get("y", 560)
        for ln in kw["text"].split("\n"):
            w = d.textlength(ln, font=f)
            x = (W - w) / 2
            d.rectangle((x - 30, y - 18, x + w + 30, y + size + 22), fill=(255, 226, 50))
            d.text((x, y - 6), ln, font=f, fill=M.INK)
            y += size + 52
    elif kind == "punch":
        size = kw.get("size", 50)
        f = M.font(size, True)
        w = d.textlength(kw["text"], font=f)
        x0, y1 = 60, kw.get("y", 1440)
        d.rectangle((x0, y1 - size - 44, x0 + w + 56, y1), fill=M.INK)
        d.text((x0 + 28, y1 - size - 28), kw["text"], font=f, fill="white")
    elif kind == "kakao":
        # 카톡 알림 카드: 흰 둥근 카드 + 노란 프로필 + 이름 + 메시지 (+ 작은 사진)
        y0 = kw.get("y", 360)
        x0, x1 = 50, W - 50
        tf, nf = M.font(kw.get("size", 40), True), M.font(32, True)
        thumb = kw.get("thumb")
        tw = 170 if thumb else 0
        maxw = x1 - x0 - 150 - tw - 40
        lines, line = [], ""
        for ch in kw["text"]:
            if ch == "\n" or d.textlength(line + ch, font=tf) > maxw:
                lines.append(line); line = "" if ch == "\n" else ch
            else:
                line += ch
        lines.append(line)
        lh = kw.get("size", 40) + 14
        h = max(70 + lh * len(lines) + 30, tw + 40 if thumb else 0)
        d.rounded_rectangle((x0 + 6, y0 + 10, x1 + 6, y0 + h + 10), radius=34, fill=(0, 0, 0, 70))
        d.rounded_rectangle((x0, y0, x1, y0 + h), radius=34, fill=(255, 255, 255, 250), outline=(30, 30, 30, 255), width=4)
        d.rounded_rectangle((x0 + 28, y0 + 28, x0 + 118, y0 + 118), radius=26, fill=(254, 229, 0))
        d.text((x0 + 73, y0 + 73), kw.get("icon", kw.get("name", "남편")[0]), font=M.font(44, True), fill=(60, 40, 30), anchor="mm")
        d.text((x0 + 140, y0 + 26), kw.get("name", "남편"), font=nf, fill=(60, 60, 60))
        d.text((x1 - 30 - tw, y0 + 30), kw.get("when", "지금"), font=M.font(26, False), fill=(150, 150, 150), anchor="ra")
        yy = y0 + 76
        for ln in lines:
            d.text((x0 + 140, yy), ln, font=tf, fill=M.INK); yy += lh
        if thumb:
            th = Image.open(thumb).convert("RGB")
            s = min(th.size); th = th.crop(((th.width - s) // 2, (th.height - s) // 2, (th.width + s) // 2, (th.height + s) // 2)).resize((tw, tw))
            mask = Image.new("L", (tw, tw), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw, tw), radius=22, fill=255)
            lay.paste(th, (x1 - 24 - tw, y0 + (h - tw) // 2), mask)
    elif kind == "cart":
        # 쇼핑앱 장바구니 카드: 상품 줄(사진+이름+값) + 합계 + 결제 버튼
        y0 = kw.get("y", 360); x0, x1 = 90, W - 90
        items = kw["items"]; rh = 150
        h = 96 + rh * len(items) + 190
        d.rounded_rectangle((x0 + 6, y0 + 10, x1 + 6, y0 + h + 10), radius=36, fill=(0, 0, 0, 70))
        d.rounded_rectangle((x0, y0, x1, y0 + h), radius=36, fill=(255, 255, 255, 252), outline=(30, 30, 30, 255), width=4)
        d.rounded_rectangle((x0, y0, x1, y0 + 86), radius=36, fill=(255, 122, 154))
        d.rectangle((x0, y0 + 50, x1, y0 + 86), fill=(255, 122, 154))
        d.text((x0 + 40, y0 + 43), kw.get("title", "장바구니"), font=M.font(42, True), fill="white", anchor="lm")
        d.text((x1 - 40, y0 + 43), f"{len(items)}개", font=M.font(34, True), fill="white", anchor="rm")
        yy = y0 + 104
        for thumb, name, price in items:
            th = Image.open(thumb).convert("RGB")
            s2 = min(th.size); th = th.crop(((th.width - s2) // 2, (th.height - s2) // 2, (th.width + s2) // 2, (th.height + s2) // 2)).resize((124, 124))
            mask = Image.new("L", (124, 124), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, 124, 124), radius=20, fill=255)
            lay.paste(th, (x0 + 30, yy), mask)
            d.text((x0 + 178, yy + 34), name, font=M.font(38, True), fill=M.INK, anchor="lm")
            d.text((x0 + 178, yy + 90), price, font=M.font(36, True), fill=(230, 70, 110), anchor="lm")
            yy += rh
        d.line((x0 + 30, yy + 6, x1 - 30, yy + 6), fill=(220, 220, 220), width=3)
        d.text((x0 + 40, yy + 52), "합계", font=M.font(38, True), fill=(90, 90, 90), anchor="lm")
        d.text((x1 - 40, yy + 52), kw.get("total", ""), font=M.font(50, True), fill=M.INK, anchor="rm")
        d.rounded_rectangle((x0 + 30, yy + 96, x1 - 30, yy + 170), radius=26, fill=(255, 122, 154))
        d.text(((x0 + x1) // 2, yy + 133), kw.get("button", "결제 완료!"), font=M.font(40, True), fill="white", anchor="mm")
    bb = lay.getbbox()
    return lay.crop(bb), ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)


def overlay(fr, els, t, narr, idx, n):
    img = fr.convert("RGBA")
    # 위쪽 어둡게(글자 잘 보이게)
    grad = Image.new("L", (1, 380))
    grad.putdata([int(150 * (1 - y / 380) ** 1.6) for y in range(380)])
    top = Image.new("RGBA", (W, 380), (0, 0, 0, 255))
    top.putalpha(grad.resize((W, 380)))
    img.alpha_composite(top, (0, 0))
    d = ImageDraw.Draw(img)
    seg = (W - 120 - 8 * (n - 1)) / n
    for i in range(n):
        x = 60 + i * (seg + 8)
        d.rounded_rectangle((x, 300, x + seg, 308), radius=4, fill=(255, 255, 255, 255) if i <= idx else (255, 255, 255, 90))
    k = M.ease_out(M.clamp(t / 0.3))
    txt = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
    ImageDraw.Draw(txt).text((60, 10), narr, font=M.font(64, True), fill=(255, 255, 255, int(255 * k)),
                             stroke_width=4, stroke_fill=(20, 20, 20, int(255 * k)))
    img.alpha_composite(txt, (0, int(180 - 20 * (1 - k))))
    for kind, te, spr, (cx, cy), until in els:
        if until is not None and t > until:
            continue
        if t < te:
            continue
        k = M.clamp((t - te) / 0.28)
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if kind == "timerx":
            tmp.paste(spr, (0, 0)) if spr.size == (W, H) else tmp.paste(spr, (int(cx - spr.width / 2), int(cy - spr.height / 2)))
        elif kind in ("kakao", "cart"):
            kk = M.ease_out_back(M.clamp((t - te) / 0.35))
            s2 = spr.copy()
            if kk < 1:
                s2.putalpha(s2.getchannel("A").point(lambda v: int(v * M.clamp(kk * 1.6))))
            tmp.paste(s2, (int(cx - s2.width / 2), int(cy - s2.height / 2 - (1 - kk) * 140)))
        elif kind == "punch":
            off = int((1 - M.ease_out(k)) * -(spr.width + 80))
            tmp.paste(spr, (int(cx - spr.width / 2) + off, int(cy - spr.height / 2)))
        else:
            sc = max(0.05, M.ease_out_back(k))
            s2 = spr.resize((max(1, int(spr.width * sc)), max(1, int(spr.height * sc))), Image.BICUBIC)
            if k < 1:
                s2.putalpha(s2.getchannel("A").point(lambda v: int(v * min(1, k * 2.5))))
            dx = dy = 0
            if kind == "sfx" and t - te < 0.6:
                dx, dy = random.randint(-5, 5), random.randint(-5, 5)
            tmp.paste(s2, (int(cx - s2.width / 2 + dx), int(cy - s2.height / 2 + dy)))
        img = Image.alpha_composite(img, tmp)
    tf = M.font(30, True)
    d = ImageDraw.Draw(img)
    d.text((W - 60 - d.textlength("@oneulmom.toon", font=tf), 330), "@oneulmom.toon", font=tf,
           fill=(255, 255, 255, 220), stroke_width=2, stroke_fill=(20, 20, 20, 200))
    return img.convert("RGB")


def build(ep, out):
    random.seed(3)
    np.random.seed(3)
    work = ep["work"]
    fdir = f"{work}/_frames"
    os.makedirs(fdir, exist_ok=True)
    for f in os.listdir(fdir):
        os.remove(os.path.join(fdir, f))
    segs = ep["segs"]
    n = len(segs)
    fi, t0 = 0, 0.0
    audio_parts, events, music_spans = [], [], []
    prev_last = None
    TR = 0.2
    # 표지
    if ep.get("cover"):
        cd = ep.get("cover_dur", 1.5)
        for j in range(int(cd * FPS)):
            fr = M.frame_cover({"cover": ep["cover"]}, j / FPS, cd)
            fr.save(f"{fdir}/{fi:05d}.jpg", quality=92)
            fi += 1
        prev_last = fr
        audio_parts.append(np.zeros(int(SR * cd), np.float32))
        t0 = cd
    for idx, s in enumerate(segs):
        frames = clip_frames(s["clip"], s["start"], s["dur"])
        els = []
        for e in s.get("els", []):
            e = dict(e)
            kind, te = e.pop("kind"), e.pop("t")
            until = e.pop("until", None)
            static = e.pop("static", False)
            spr, c = sprite_full(kind, **e)
            if static:
                kind = "timerx"
            els.append((kind, te, spr, c, until))
            if kind != "timerx":
                events.append((t0 + te, {"punch": "ding", "hook": "bang", "kakao": "ding", "cart": "ding"}.get(kind, "pop")))
        events.append((t0, "whoosh"))
        for ev in s.get("sounds", []):
            events.append((t0 + ev[0], ev[1]))
        if s.get("music") == "lullaby":
            music_spans.append((t0, s["dur"]))
        zm = s.get("zoom")  # (cx, cy, z0, z1): 1080x1920 좌표 기준 확대 중심과 시작·끝 배율
        for j, fr in enumerate(frames):
            t = j / FPS
            if zm:
                cx, cy, z0, z1 = zm
                z = z0 + (z1 - z0) * M.ease_out(min(1, t / max(0.01, s["dur"] * 0.6)))
                cw, ch = W / z, H / z
                x0 = min(max(0, cx - cw / 2), W - cw); y0 = min(max(0, cy - ch / 2), H - ch)
                fr = fr.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
            img = overlay(fr, els, t, s["narr"], idx, n)
            if prev_last is not None and t < TR:
                k = M.ease_out(t / TR)
                off = int(W * (1 - k))
                comp = Image.new("RGB", (W, H), "white")
                comp.paste(prev_last, (off - W, 0))
                comp.paste(img, (off, 0))
                img_out = comp
            else:
                img_out = img
            img_out.save(f"{fdir}/{fi:05d}.jpg", quality=92)
            fi += 1
        prev_last = img
        a = clip_audio(s["clip"], s["start"], len(frames) / FPS) * s.get("clip_vol", 0.9)
        audio_parts.append(a)
        t0 += len(frames) / FPS
    for j in range(int(0.5 * FPS)):
        prev_last.save(f"{fdir}/{fi:05d}.jpg", quality=92)
        fi += 1
    total = fi / FPS
    audio = np.zeros(int(SR * total), np.float32)
    cat = np.concatenate(audio_parts)
    audio[: len(cat)] += cat[: len(audio)]
    bg = M.bgm(total, mood=ep.get("mood", "cute"), vol=ep.get("bgm_vol", 0.04))[: len(audio)]
    for (mt0, mdur) in music_spans:  # 자장가 구간: 배경음 줄이고 자장가 얹기
        a0, a1 = int(SR * mt0), min(len(audio), int(SR * (mt0 + mdur)))
        bg[a0:a1] *= 0.15
        lul = lullaby(mdur)
        audio[a0:a0 + len(lul)] += lul[: len(audio) - a0]
    audio[: len(bg)] += bg
    for te, name in events:
        sfx = M.SFX[name]() * 0.7
        st = int(SR * te)
        if st < len(audio):
            audio[st:st + len(sfx)] += sfx[: len(audio) - st]
    audio = audio / max(1e-6, np.abs(audio).max()) * 0.9
    wav = f"{work}/_audio.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((audio * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{fdir}/%05d.jpg", "-i", wav,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)
    return total


if __name__ == "__main__":
    ns = {}
    exec(open(sys.argv[1]).read(), ns)
    print("길이", round(build(ns["EP"], ns["OUT"]), 2), "초 →", ns["OUT"])
