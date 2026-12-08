"""그림 한 장을 9:16 '가짜 클립'으로: 흐린 배경 위에 그림을 놓고 천천히 확대(영상 한도 걸렸을 때 임시용)."""
import sys, subprocess
from PIL import Image, ImageFilter
src, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
W, H = 720, 1280
im = Image.open(src).convert("RGB")
bg = im.resize((W, int(im.height * W / im.width * 1.6))).filter(ImageFilter.GaussianBlur(30))
bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H)) if bg.height >= H else bg.resize((W, H))
fg = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS)
base = bg.copy(); base.paste(fg, (0, (H - fg.height) // 2))
base.save("/tmp/_still.png")
n = int(dur * 30)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", "/tmp/_still.png", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
    "-vf", f"scale=1440:2560,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30",
    "-t", str(dur), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out], check=True)
