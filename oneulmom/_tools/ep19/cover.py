"""오늘맘 4화 표지 — 큰 질문 제목 + 2컷(레이저 눈) 그림."""
from PIL import Image, ImageDraw, ImageFont
D = "/home/claude/toon/ep19/b"
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
INK, GRAY = (20, 20, 20), (150, 150, 150)
W, H, PX, PW = 1080, 1350, 60, 960
f = lambda s, b=False: ImageFont.truetype(FK if b else FB, s, index=1)

im = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(im)
# 시리즈 라벨
tag = "엄마 속 터지는 날 ⑦"
tf = f(34, True)
tw = d.textlength(tag, font=tf)
d.rounded_rectangle((PX, 64, PX + tw + 48, 124), radius=30, fill=INK)
d.text((PX + 24, 72), tag, font=tf, fill="white")
# 제목
T1, T2 = "아기 둘이 감기에 걸렸다.", "환자는 셋이다."
fs = 88
while max(d.textlength(T1, font=f(fs, True)), d.textlength(T2, font=f(fs, True))) > PW: fs -= 2
d.text((PX, 150), T1, font=f(fs, True), fill=INK)
d.text((PX, 150 + int(fs * 1.27)), T2, font=f(fs, True), fill=INK)
# 그림
TOP, BOT = 410, 1300
ph = BOT - TOP
rh = round(ph * 1122 / PW)
y0 = 250
art = Image.open(f"{D}/oneulmom_19_rawD.png").convert("RGB").crop((0, y0, 1122, y0 + rh)).resize((PW, ph), Image.LANCZOS)
im.paste(art, (PX, TOP))
d.rectangle((PX - 3, TOP - 3, PX + PW + 2, BOT + 2), outline=INK, width=6)
s = "@oneulmom.toon"
af = f(24, True)
d.text((PX + PW - d.textlength(s, font=af), BOT + 12), s, font=af, fill=GRAY)
sw = "넘겨 보기 →"
# d.text((PX + PW - d.textlength(sw, font=f(30)), 300), sw, font=f(30), fill=GRAY)
im.save(f"{D}/oneulmom_19_rawCOVER.png")
