import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
clip, t, out = sys.argv[1], sys.argv[2], sys.argv[3]
subprocess.run(["ffmpeg","-v","error","-y","-ss",t,"-i",clip,"-frames:v","1","-vf","scale=1080:1920","/tmp/_g.png"],check=True)
im = Image.open("/tmp/_g.png").convert("RGB"); d = ImageDraw.Draw(im)
f = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 28, index=1)
for x in range(0,1081,120):
    d.line((x,0,x,1920),fill=(255,0,0),width=2); d.text((x+4,4),str(x),font=f,fill=(255,0,0))
for y in range(0,1921,160):
    d.line((0,y,1080,y),fill=(0,0,255),width=2); d.text((4,y+4),str(y),font=f,fill=(0,0,255))
im.resize((540,960)).save(out)
