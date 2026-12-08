"""그림 한 장을 부위별 레이어로 나눠 포토샵 타임라인처럼 움직이는 9:16 클립 (Veo가 거절한 컷용).
usage: python3 puppet.py <config.py> <out.mp4>
config 에 IMG, DUR, PARTS(list of dict), FX(list of dict) 정의.
PART: box=(x0,y0,x1,y1), pivot=(x,y), feather=px, motion=fn(t)->(dx,dy,rot_deg,sx,sy)
FX: kind="puff"|"crumb", 위치·시간.
"""
import sys, math, subprocess, os, runpy
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

cfg = runpy.run_path(sys.argv[1]); out = sys.argv[2]
FPS = 24; W, H = 1080, 1920
base = Image.open(cfg["IMG"]).convert("RGBA")
BW, BH = base.size
scale = W / BW; fh = int(BH * scale)
bg = base.convert("RGB").resize((W, int(BH * W / BW * 1.6))).filter(ImageFilter.GaussianBlur(30))
bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H)) if bg.height >= H else bg.resize((W, H))

def part_layer(p):
    x0, y0, x1, y1 = p["box"]; f = p.get("feather", 18)
    crop = base.crop((x0, y0, x1, y1))
    m = Image.new("L", crop.size, 0); d = ImageDraw.Draw(m)
    if p.get("shape", "ellipse") == "ellipse":
        d.ellipse((f, f, crop.width - f, crop.height - f), fill=255)
    else:
        d.rounded_rectangle((f, f, crop.width - f, crop.height - f), radius=f * 2, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(f / 2))
    crop.putalpha(m)
    return crop

layers = [(p, part_layer(p)) for p in cfg["PARTS"]]

def transform(img, piv_local, dx, dy, rot, sx, sy):
    w, h = img.size
    big = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    ox, oy = w // 2, h // 2
    big.paste(img, (ox, oy))
    px, py = piv_local[0] + ox, piv_local[1] + oy
    if sx != 1 or sy != 1:
        nw, nh = int(big.width * sx), int(big.height * sy)
        big = big.resize((nw, nh), Image.BICUBIC)
        px, py = px * sx, py * sy
    if rot:
        big = big.rotate(rot, resample=Image.BICUBIC, center=(px, py))
    return big, (px, py)

def frame(t):
    im = base.copy()
    for p, lay in layers:
        dx, dy, rot, sx, sy = p["motion"](t)
        x0, y0 = p["box"][:2]
        piv = (p["pivot"][0] - x0, p["pivot"][1] - y0)
        big, (px, py) = transform(lay, piv, dx, dy, rot, sx, sy)
        im.alpha_composite(big, (int(round(p["pivot"][0] - px + dx)), int(round(p["pivot"][1] - py + dy))))
    d = ImageDraw.Draw(im)
    for fx in cfg.get("FX", []):
        t0, t1 = fx["t"]
        period = fx.get("every")
        tt = ((t - t0) % period) if period else (t - t0)
        span = t1 - t0
        if t < t0 or (not period and t > t1) or tt > span:
            continue
        k = tt / span
        if fx["kind"] == "puff":
            x, y = fx["xy"]; x += fx.get("drift", (-60, -40))[0] * k; y += fx.get("drift", (-60, -40))[1] * k
            a = int(230 * (1 - k)); r = 14 + 22 * k
            for ox, oy, rr in ((0, 0, 1.0), (r * 0.9, -r * 0.3, 0.75), (-r * 0.8, -r * 0.2, 0.7)):
                d.ellipse((x + ox - r * rr, y + oy - r * rr, x + ox + r * rr, y + oy + r * rr), fill=(255, 255, 255, a), outline=(120, 100, 110, a), width=3)
        elif fx["kind"] == "crumb":
            x, y = fx["xy"]; y += 90 * k * k; x += fx.get("dx", 6) * k
            a = int(255 * (1 - k * 0.6))
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(245, 205, 90, a), outline=(150, 110, 40, a), width=2)
    fg = im.convert("RGB").resize((W, fh), Image.LANCZOS)
    c = bg.copy(); c.paste(fg, (0, (H - fh) // 2))
    return c

n = int(cfg["DUR"] * FPS)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", out], stdin=subprocess.PIPE)
for i in range(n):
    p.stdin.write(np.asarray(frame(i / FPS)).tobytes())
p.stdin.close(); p.wait()
print("done", out, n, "frames")
