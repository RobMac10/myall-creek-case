"""Silhouettes (not likenesses) and the visual QR for the Myall Creek case app."""
import sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, "/workspace/new-cases")
from qr_emblem import make_qr, verify_qr, INK, GOLD

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "assets"
CREAM = (247, 240, 227)
URL = "https://robmac10.github.io/myall-creek-case/"

def font(size, bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def card(label):
    im = Image.new("RGB", (600, 800), CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 589, 789), outline=GOLD, width=6)
    d.rectangle((22, 22, 577, 777), outline=GOLD, width=2)
    f = font(22)
    w = d.textbbox((0, 0), label, font=f)[2]
    x = (600 - w) // 2
    d.rectangle((x - 12, 700, x + w + 12, 738), fill=(255, 250, 240), outline=GOLD, width=2)
    d.text((x, 706), label, font=f, fill=INK)
    return im, d

def bust(d, head="round"):
    # shoulders
    d.polygon([(170, 610), (190, 380), (410, 380), (430, 610)], fill=INK)
    d.rectangle((272, 330, 328, 390), fill=INK)  # neck
    if head == "wig":
        d.ellipse((215, 175, 385, 345), fill=INK)          # head
        d.rounded_rectangle((195, 230, 245, 400), radius=24, fill=INK)  # wig side
        d.rounded_rectangle((355, 230, 405, 400), radius=24, fill=INK)
        pass

    else:
        d.ellipse((225, 185, 375, 345), fill=INK)
        d.polygon([(250, 380), (300, 440), (350, 380)], fill=CREAM)  # high collar

def document(d):
    d.rectangle((190, 150, 410, 610), fill=INK)
    d.rectangle((190, 150, 210, 610), fill=GOLD)
    for y in (230, 270, 310, 350, 390, 430):
        d.line((240, y, 380, y), fill=CREAM, width=4)
    d.ellipse((330, 500, 390, 560), outline=GOLD, width=6)  # seal

im, d = card("Sir Thomas Brisbane"); bust(d, "round"); im.save(A / "portraits" / "brisbane.png")
im, d = card("Justice William Burton"); bust(d, "wig"); im.save(A / "portraits" / "burton.png")
im, d = card("Proclamation, 1824"); document(d); im.save(A / "portraits" / "proclamation.png")

def emblem_scales(size=420):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size / 420
    c = INK + (255,)
    d.rectangle((200*s, 70*s, 220*s, 330*s), fill=c)                 # post
    d.ellipse((193*s, 52*s, 227*s, 86*s), fill=c)                     # finial
    d.rectangle((70*s, 100*s, 350*s, 116*s), fill=c)                  # beam
    d.polygon([(130*s, 330*s), (290*s, 330*s), (310*s, 360*s), (110*s, 360*s)], fill=c)  # base
    for cx in (95, 325):
        d.line((cx*s, 116*s, (cx-48)*s, 220*s), fill=c, width=int(6*s))
        d.line((cx*s, 116*s, (cx+48)*s, 220*s), fill=c, width=int(6*s))
        d.chord(((cx-62)*s, 180*s, (cx+62)*s, 262*s), 0, 180, fill=c)  # pan
    return im

em = emblem_scales()
qr = make_qr(URL, em, A / "myall-creek-app-qr-scales.png")
verify_qr(qr, URL)
em.save(ROOT / "tools" / "emblem-scales.png")
print("ok", qr)
