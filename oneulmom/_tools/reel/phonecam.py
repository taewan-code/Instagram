"""16화: 테이블 위 아기 모니터 기계를 '거치대에 세운 폰(홈캠 화면)'으로 바꾸는 패치.
pad 좌표(1122x1995)에서 패치(RGBA)를 만들고, Veo 클립(720x1280) 프레임마다 덮어씀."""
import sys, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CFG = {
    # body: 모니터 본체, ant: 안테나, scr: 화면 속 쌍둥이 잘라올 영역(가로 2.1:1), cup: 펜꽂이(앞에 남김)
    "D": dict(body=(786, 1126, 994, 1300), ant=(946, 1072, 994, 1142), scr=(826, 1168, 942, 1223),
              phone=(776, 1160, 1004, 1276), cup=(978, 1244, 1122, 1400)),
    "E": dict(body=(770, 1156, 970, 1330), ant=(920, 1110, 968, 1186), scr=(810, 1192, 920, 1244),
              phone=(760, 1188, 984, 1304), cup=(968, 1250, 1122, 1420)),
}
LINE = (88, 58, 48)


def font(sz):
    for f in ["/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        try:
            return ImageFont.truetype(f, sz)
        except OSError:
            pass
    return ImageFont.load_default()


def make_patch(pad_path, k):
    c = CFG[k]
    src = Image.open(pad_path).convert("RGB")
    a = np.array(src)
    # 1) 모니터(본체+안테나) 지우기: 인페인트 (펜꽂이는 원본 유지)
    m = np.zeros(a.shape[:2], np.uint8)
    for (x0, y0, x1, y1) in (c["body"], c["ant"]):
        m[y0:y1, x0:x1] = 255
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    cx0, cy0, cx1, cy1 = c["cup"]
    keep = np.zeros_like(m); keep[cy0:cy1, cx0:cx1] = 255
    m[keep > 0] = 0
    inp = cv2.inpaint(a[:, :, ::-1].copy(), m, 9, cv2.INPAINT_TELEA)[:, :, ::-1]
    out = Image.fromarray(inp)
    # 2) 폰 + 거치대 그리기
    px0, py0, px1, py1 = c["phone"]
    w, h = px1 - px0, py1 - py0
    d = ImageDraw.Draw(out)
    # 그림자
    sh = Image.new("L", out.size, 0); ImageDraw.Draw(sh).ellipse((px0 + 10, py1 + 8, px1 - 6, py1 + 30), fill=90)
    out.paste((150, 110, 100), (0, 0), sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(out)
    # 거치대(크림색 받침)
    sx = (px0 + px1) // 2
    d.polygon([(sx - 70, py1 + 22), (sx + 70, py1 + 22), (sx + 52, py1 - 14), (sx - 52, py1 - 14)], fill=(250, 240, 228), outline=LINE)
    d.line([(sx - 70, py1 + 22), (sx + 70, py1 + 22)], fill=LINE, width=4)
    # 폰 케이스(연보라) + 화면
    d.rounded_rectangle((px0, py0, px1, py1), radius=24, fill=(206, 186, 238), outline=LINE, width=5)
    b = 11
    sx0, sy0, sx1, sy1 = px0 + b + 4, py0 + b, px1 - b - 4, py1 - b
    d.rounded_rectangle((px0 + b - 3, py0 + b - 3, px1 - b + 3, py1 - b + 3), radius=16, fill=(38, 36, 46))
    scr = src.crop(c["scr"]).resize((sx1 - sx0, sy1 - sy0), Image.LANCZOS)
    msk = Image.new("L", scr.size, 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, scr.width - 1, scr.height - 1), radius=12, fill=255)
    out.paste(scr, (sx0, sy0), msk)
    # 홈캠 앱 표시: 빨간 점 + LIVE
    d.ellipse((sx0 + 10, sy0 + 9, sx0 + 22, sy0 + 21), fill=(240, 60, 70))
    d.text((sx0 + 27, sy0 + 5), "LIVE", font=font(15), fill=(255, 255, 255), stroke_width=2, stroke_fill=(60, 40, 40))
    # 카메라 구멍 + 하이라이트
    d.ellipse((px0 + 3, (py0 + py1) // 2 - 4, px0 + 11, (py0 + py1) // 2 + 4), fill=(60, 50, 70))
    d.line([(sx1 - 40, sy0 + 6), (sx1 - 10, sy0 + 6)], fill=(255, 255, 255), width=3)
    # 3) 패치 알파 = 바뀐 영역(본체/안테나/폰/거치대) 부드럽게
    alpha = Image.new("L", out.size, 0); ad = ImageDraw.Draw(alpha)
    for bx in (c["body"], c["ant"], (px0, py0, px1, py1 + 34)):
        ad.rectangle((bx[0] - 14, bx[1] - 14, bx[2] + 14, bx[3] + 14), fill=255)
    ad.rectangle(c["cup"], fill=0)
    ad.rounded_rectangle((px0, py0, px1, py1), radius=24, fill=255)  # 폰은 펜꽂이 앞
    alpha = alpha.filter(ImageFilter.GaussianBlur(4))
    patch = out.convert("RGBA"); patch.putalpha(alpha)
    return out, patch


def apply_clip(clip_in, clip_out, patch, t0=0.0, dur=None):
    """Veo 클립 각 프레임에 패치 덮기 (패치는 pad 1122x1995 → 프레임 크기로 축소)."""
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                            "-of", "csv=p=0", clip_in], capture_output=True, text=True).stdout.strip().split(",")
    W, H = int(probe[0]), int(probe[1]); fr = probe[2]
    pp = patch.resize((W, H), Image.LANCZOS)
    tmp = "/tmp/_phonepatch.png"; pp.save(tmp)
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(t0)] + (["-t", str(dur)] if dur else []) + ["-i", clip_in, "-i", tmp,
           "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a?",
           "-c:v", "libx264", "-crf", "16", "-c:a", "aac", clip_out]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    k, pad = sys.argv[1], sys.argv[2]
    still, patch = make_patch(pad, k)
    still.save(sys.argv[3])
    if len(sys.argv) > 5:
        apply_clip(sys.argv[4], sys.argv[5], patch, float(sys.argv[6]) if len(sys.argv) > 6 else 0.0,
                   float(sys.argv[7]) if len(sys.argv) > 7 else None)
