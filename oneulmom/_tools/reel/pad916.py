import sys
from PIL import Image, ImageFilter
def pad(src, dst):
    im = Image.open(src).convert('RGB')
    if im.size != (1122, 1402): im = im.resize((1122, 1402), Image.LANCZOS)
    W, H = 1122, 1995
    bg = im.resize((W, int(im.height * W / im.width * 1.6))).filter(ImageFilter.GaussianBlur(40))
    bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H))
    bg.paste(im, (0, (H - im.height) // 2)); bg.save(dst, quality=92)
if __name__ == "__main__":
    pad(sys.argv[1], sys.argv[2])
