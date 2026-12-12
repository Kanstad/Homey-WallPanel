"""Render a fictional WallPanel UI animation, not a firmware or hardware recording.

Usage: python render-wallpanel-preview.py
Requires Pillow and the DejaVu fonts (override font directory with DEJAVU_FONTS).
"""
import math
import os
import random
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 800, 480
SCREEN = (85, 73, 715, 399)
FONT_DIR = Path(os.environ.get("DEJAVU_FONTS", "/usr/share/fonts/truetype/dejavu"))
OUT = Path(__file__).with_name("wallpanel-tour.gif")

@lru_cache
def font(size, style="regular"):
    filename = {"regular": "DejaVuSans.ttf", "bold": "DejaVuSans-Bold.ttf",
                "mono": "DejaVuSansMono.ttf"}[style]
    return ImageFont.truetype(str(FONT_DIR / filename), size)

def text(d, xy, label, size, fill="#ecf4ff", style="regular", anchor="lt"):
    d.text(xy, label, font=font(size, style), fill=fill, anchor=anchor)

def rr(d, box, radius, fill, outline=None):
    d.rounded_rectangle(box, radius, fill=fill, outline=outline)

def symbol(d, name, x, y, color, scale=1):
    def p(dx,dy): return (x+dx*scale,y+dy*scale)
    def ln(points):
        d.line([p(*point) for point in points],fill=color,width=max(1,round(scale*2)))
    if name == "home":
        ln([(-10,-1),(0,-10),(10,-1)]); ln([(-7,-2),(-7,8),(7,8),(7,-2)])
        ln([(-2,8),(-2,2),(2,2),(2,8)])
    elif name == "light":
        d.arc((*p(-7,-10),*p(7,5)), 145,395, fill=color,width=max(1,round(scale*2)))
        ln([(-6,1),(-4,4),(-4,6),(4,6),(4,4),(6,1)]); ln([(-3,9),(3,9)])
    elif name == "therm":
        d.rounded_rectangle((*p(-2,-10),*p(2,4)),radius=scale*2,outline=color,width=max(1,round(scale*2)))
        d.ellipse((*p(-5,1),*p(5,11)),outline=color,width=max(1,round(scale*2)))
        d.ellipse((*p(-2,4),*p(2,8)),fill=color)

def touch(im, x, y, progress):
    if not 0 <= progress < 1:
        return im
    layer = Image.new("RGBA", im.size)
    d = ImageDraw.Draw(layer)
    r = int(11 + 21 * progress)
    d.ellipse((x-r,y-r,x+r,y+r), fill=(137,201,255,int(42*(1-progress))),
              outline=(158,221,255,int(255*(1-progress))), width=3)
    d.ellipse((x-7,y-7,x+7,y+7),fill=(224,244,255,int(220*(1-progress))))
    return Image.alpha_composite(im.convert("RGBA"),layer).convert("RGB")

rng = random.Random(1337)
cols = [(rng.randrange(10, 22), rng.randrange(-12, 20), rng.choice((0.65,0.8,1,1.2,1.4)),
         "".join(rng.choice("01ABCDEF{}<>+=#&@") for _ in range(47)))
        for i in range(36)]

def matrix(d, t):
    rr(d, SCREEN, 12, "#04100b")
    # Heads fall at different speeds; fixed seed gives a reproducible animation.
    for i, (tail, offset, speed, line) in enumerate(cols):
        x = 94 + i*17
        pos = (t*13*speed + offset) % 43
        for j in range(tail):
            y = int(90 + (pos-j)*16)
            if not 83 <= y <= 382:
                continue
            rgb = (177,255,195) if j==0 else (12+int(24*(1-j/tail)),45+int(143*(1-j/tail)),31+int(52*(1-j/tail)))
            text(d,(x,y),line[int(pos*2-j+t*3)%len(line)],13,rgb,"mono")
    rr(d,(259,164,541,301),21,"#061b11","#3a895f")
    text(d,(400,195),"EASTER EGG",13,"#8decad","bold","mm")
    text(d,(400,248),"13:37",67,"#d7ffe4","mono","mm")

def dashboard(d, lighting):
    rr(d,SCREEN,12,"#111c2b")
    rr(d,(95,83,150,389),9,"#0d1725")
    for key,y in (("home",147),("light",203),("therm",259)):
        is_active = (key == "light" if lighting else key == "home")
        if is_active:
            rr(d,(104,y-19,141,y+19),8,"#234563")
        symbol(d,key,122,y,"#a6daff" if is_active else "#a0afc7",1)
    text(d,(172,100),"HOMEY WALLPANEL",12,"#9eb7d5","bold")
    text(d,(691,101),"13:36",15,"#deefff","mono","rt")
    d.line((172,124,691,124),fill="#2a3f57",width=1)
    if lighting:
        text(d,(172,148),"Lighting",29,style="bold")
        rr(d,(172,203,691,305),13,"#1b3046","#304a64")
        rr(d,(187,228,226,267),9,"#243d58")
        symbol(d,"light",206,248,"#9ad5ff")
        text(d,(245,235),"Demo lamp",22,style="bold")
        text(d,(245,264),"Simulated control",13,"#b0c3da")
        rr(d,(614,236,666,264),14,"#53667d")
        d.ellipse((619,240,639,260),fill="#edf5ff")
    else:
        text(d,(172,148),"Overview",29,style="bold")
        rr(d,(172,205,423,326),13,"#1b3046","#304a64")
        rr(d,(437,205,691,326),13,"#1b3046","#304a64")
        text(d,(188,225),"ROOM TEMPERATURE",12,"#bad1e8","bold")
        text(d,(188,258),"21.5 °C",30,style="bold")
        text(d,(453,225),"LIGHTING",12,"#bad1e8","bold")
        text(d,(453,258),"Demo lamp",26,style="bold")
        text(d,(453,293),"Off",14,"#adbfda")
        symbol(d,"therm",396,237,"#9ad5ff")
        symbol(d,"light",664,237,"#9ad5ff")
    text(d,(172,360),"DEMO DATA",11,"#93abc5","bold")

def frame(t):
    im = Image.new("RGB",(W,H),"#eaf0f6")
    d = ImageDraw.Draw(im)
    text(d,(61,24),"Homey WallPanel",24,"#17293d","bold")
    text(d,(740,32),"ILLUSTRATED PREVIEW",12,"#3f5870","bold","rt")
    rr(d,(69,68,731,420),24,"#d8e2ed")
    rr(d,(62,60,738,413),24,"#202d3c","#394b60")
    rr(d,(74,67,726,405),16,"#0b121d","#39495e")
    if t < 1.3:
        rr(d,SCREEN,12,"#0a111b")
        text(d,(400,216),"13:36",72,"#62738d","mono","mm")
        text(d,(400,279),"DIMMED",12,"#7487a1","bold","mm")
        phase, label = 1, "First touch wakes the screen"
    elif t < 3.1:
        dashboard(d,False)
        phase,label = (1,"First touch wakes the screen") if t < 2.65 else (2,"Next touch opens Lighting")
    elif t < 5.25:
        dashboard(d,True)
        phase,label = 2,"Next touch opens Lighting"
    elif t < 6:
        rr(d,SCREEN,12,"#0a111b")
        text(d,(400,216),"13:36",72,"#718bb0","mono","mm")
        text(d,(400,279),"CLOCK SCREENSAVER",12,"#8398b2","bold","mm")
        phase,label = 3,"At 13:37, the idle clock turns into Matrix rain"
    else:
        matrix(d,t-6)
        phase,label = 3,"At 13:37, the idle clock turns into Matrix rain"
    rr(d,(62,437,93,464),9,"#21496d")
    text(d,(77,450),str(phase),15,"#ffffff","bold","mm")
    text(d,(104,450),label,17,"#17293d","bold","lm")
    for start in (1.15,2.85):
        im=touch(im,122,203,(t-start)/0.60)
    return im

def main():
    # 9 seconds, 10 fps. A shared palette keeps UI colors consistent between frames.
    frames = [frame(i/10) for i in range(90)]
    sample = Image.new("RGB",(W,H*12))
    for j,i in enumerate((0,12,13,17,28,29,32,59,60,65,76,89)):
        sample.paste(frames[i],(0,j*H))
    palette = sample.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    frames = [im.quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
    frames[0].save(OUT,save_all=True,append_images=frames[1:],duration=100,loop=0,
                   optimize=True,disposal=1)
    with Image.open(OUT) as result:
        total=0
        for i in range(result.n_frames):
            result.seek(i)
            total+=result.info.get("duration",0)
            assert result.convert("RGB").size == (W,H)
        assert total == 9000, total
        print(f"{OUT.name}: {W}x{H}, {result.n_frames} encoded frames, {total/1000:.1f}s, {OUT.stat().st_size:,} bytes")

if __name__ == "__main__":
    main()
