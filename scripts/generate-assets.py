"""Render the original GDC illustrations. Requires Pillow (python -m pip install Pillow)."""
from math import cos, sin, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
BG = "#101b2d"
PANEL = "#17283e"
LINE = "#30445c"
MUTED = "#9db1c7"
WHITE = "#f1f5ed"
LIME = "#c7f36b"
CYAN = "#65dcd4"
CORAL = "#ff9278"
S = 2


def font(size, mono=False, bold=False):
    names = (["consolab.ttf" if bold else "consola.ttf", "DejaVuSansMono.ttf"]
             if mono else ["segoeuib.ttf" if bold else "segoeui.ttf",
                           "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"])
    for name in names:
        for base in ("C:/Windows/Fonts", "/usr/share/fonts/truetype/dejavu", ""):
            try:
                return ImageFont.truetype(str(Path(base) / name), round(size * S))
            except OSError:
                pass
    return ImageFont.load_default(size=round(size * S))


class Art:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.im = Image.new("RGB", (w * S, h * S), BG)
        self.d = ImageDraw.Draw(self.im)
        for x in range(0, w, 32):
            self.line([(x, 0), (x, h)], "#18273b")
        for y in range(0, h, 32):
            self.line([(0, y), (w, y)], "#18273b")

    def line(self, pts, color=LINE, width=1):
        self.d.line([(round(x*S), round(y*S)) for x, y in pts],
                    fill=color, width=max(1, round(width*S)), joint="curve")

    def box(self, x, y, w, h, fill=PANEL, outline=LINE, radius=12, width=1):
        self.d.rounded_rectangle((x*S, y*S, (x+w)*S, (y+h)*S),
                                 radius*S, fill=fill, outline=outline, width=width*S)

    def dot(self, x, y, r, color):
        self.d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), fill=color)

    def label(self, x, y, value, size, color=WHITE, mono=False, bold=False):
        self.d.text((x*S, y*S), value, font=font(size, mono, bold), fill=color, anchor="lt")

    def icon(self, kind, x, y, k, color):
        def stroke(points, width=3):
            self.line([(x+a*k, y+b*k) for a, b in points], color, width*k/20)
        if kind == "source":
            stroke([(-.7,-.5),(-1,0),(-.7,.5)])
            stroke([(.7,-.5),(1,0),(.7,.5)])
            stroke([(.25,-.8),(-.25,.8)])
        elif kind == "build":
            for dy in (-.5, 0, .5):
                stroke([(-.9,dy), (0,dy-.42), (.9,dy), (0,dy+.42),(-.9,dy)])
        elif kind == "learn":
            stroke([(-1,-.6),(-.4,-.75),(0,-.4),(.4,-.75),(1,-.6),
                    (1,.55),(.4,.4),(0,.75),(-.4,.4),(-1,.55),(-1,-.6)])
            stroke([(0,-.4),(0,.75)])
        elif kind == "people":
            for a,b in [(-.7,.3),(0,-.55),(.7,.3)]:
                self.dot(x+a*k,y+b*k,.23*k,color)
                stroke([(a-.38,b+.65),(a-.22,b+.34),(a+.22,b+.34),(a+.38,b+.65)])
        elif kind == "branch":
            stroke([(-.7,.8),(-.7,-.8)])
            stroke([(-.7,.3),(0,.3),(.7,-.4),(.7,-.8)])
            for a,b in [(-.7,.8),(-.7,-.8),(.7,-.8)]:
                self.dot(x+a*k,y+b*k,.18*k,color)
        else:
            stroke([(-.8,0),(0,-.8),(.8,0),(0,.8),(-.8,0)])
            self.dot(x,y,.17*k,color)

    def save(self, name):
        self.im.resize((self.w, self.h), Image.Resampling.LANCZOS).save(
            OUT / (name + ".jpg"), quality=92, subsampling=0, optimize=True)


def hero(t=0, mobile=False):
    a = Art(720, 760) if mobile else Art(1440, 500)
    if mobile:
        a.label(40, 38, "GDC / PARUL UNIVERSITY", 17, LIME, True)
        a.label(40, 90, "Build together.", 58, WHITE, bold=True)
        a.label(40, 160, "Learn together.", 58, WHITE, bold=True)
        a.label(40, 240, "VADODARA, INDIA", 16, MUTED, True)
        x, y, w, h = 65, 310, 590, 365
    else:
        a.label(65, 56, "GDC / PARUL UNIVERSITY", 19, LIME, True)
        a.label(62, 128, "Build together.", 76, WHITE, bold=True)
        a.label(62, 216, "Learn together.", 76, WHITE, bold=True)
        a.label(66, 340, "OPEN SOURCE  /  VADODARA, INDIA", 19, MUTED, True)
        x, y, w, h = 800, 56, 565, 385
    a.box(x+8,y+10,w,h,"#0b1423","#0b1423",20)
    a.box(x,y,w,h,PANEL,LINE,20,2)
    a.line([(x,y+50),(x+w,y+50)],LINE)
    for i,c in enumerate([CORAL,LIME,CYAN]):
        a.dot(x+25+i*19,y+25,5,c)
    a.label(x+w-158,y+17,"community.git",15,MUTED,True)
    cy = y + h*.57
    a.icon("source",x+w*.22,cy,35,CYAN)
    nodes = [(x+w*.43,cy),(x+w*.62,cy-65),(x+w*.62,cy+65),(x+w*.83,cy)]
    for i,j in [(0,1),(0,2),(1,3),(2,3)]:
        a.line([nodes[i],nodes[j]],"#4c7182",3)
        p = (t + i*.19 + j*.13) % 1
        u,v = nodes[i],nodes[j]
        a.dot(u[0]+(v[0]-u[0])*p,u[1]+(v[1]-u[1])*p,4,LIME)
    for i,(nx,ny) in enumerate(nodes):
        a.dot(nx,ny,13,[CYAN,LIME,CORAL,LIME][i])
        a.dot(nx,ny,5,BG)
    if mobile:
        a.label(40,710,"LEARN / BUILD / CONTRIBUTE",15,MUTED,True)
    return a


def motion(name, mobile=False):
    frames = []
    for i in range(8):
        a = hero(i/8, mobile) if name.startswith("gdc-hero") else story(name, i/8)
        frames.append(a.im.resize((a.w,a.h),Image.Resampling.LANCZOS)
                      .quantize(colors=128, dither=Image.Dither.NONE))
    frames[0].save(OUT/(name+".gif"), save_all=True, append_images=frames[1:],
                   duration=160, loop=0, optimize=True, disposal=2)


def tile(name, title, kind, accent, number):
    a = Art(600,390)
    a.box(24,24,552,342,PANEL,LINE,18)
    a.label(48,45,number+" / COMMUNITY",15,MUTED,True)
    a.icon(kind,300,185,65,accent)
    a.line([(48,294),(552,294)],LINE)
    a.label(48,313,title,29,WHITE,bold=True)
    a.save(name)


def story(name, t=0):
    a = Art(1200,440)
    if name == "community-collaboration":
        title, kinds = "Community collaboration", ["source","people","build","learn"]
    else:
        title, kinds = "Your first contribution", ["source","branch","build","spark"]
    a.label(45,35,title.upper(),19,LIME,True)
    a.label(45,69,"GDC / PARUL UNIVERSITY",15,MUTED,True)
    xs = [160,450,740,1030]
    for i in range(3):
        a.line([(xs[i]+73,250),(xs[i+1]-73,250)],LINE,3)
        p = (t+i*.2)%1
        a.dot(xs[i]+73+(xs[i+1]-xs[i]-146)*p,250,5,LIME)
    for i,(x,kind) in enumerate(zip(xs,kinds)):
        a.box(x-72,178,144,144,PANEL,LINE,24,2)
        a.icon(kind,x,250,34,[CYAN,LIME,CORAL,CYAN][i])
        a.label(x-22,343, f"0{i+1}",18,MUTED,True)
    return a


def wide(name, title, labels, kinds):
    a = Art(1200,440)
    a.label(45,35,title.upper(),19,LIME,True)
    a.label(45,69,"GDC / PARUL UNIVERSITY",15,MUTED,True)
    for i,(label,kind) in enumerate(zip(labels,kinds)):
        x = 45+i*(1110/len(labels))
        w = 1110/len(labels)-12
        a.box(x,145,w,245,PANEL,LINE,14)
        a.icon(kind,x+w/2,229,30,[CYAN,LIME,CORAL][i%3])
        a.label(x+14,330,label,18,WHITE,True)
    a.save(name)


if __name__ == "__main__":
    hero().save("gdc-hero")
    hero(mobile=True).save("gdc-hero-mobile")
    motion("gdc-hero")
    motion("gdc-hero-mobile", True)
    tile("open-source","Open Source","source",CYAN,"01")
    tile("build-together","Building Together","build",LIME,"02")
    tile("learn-together","Learning Together","learn",CORAL,"03")
    for name in ("community-collaboration","first-contribution"):
        story(name).save(name)
        motion(name)
    wide("developer-workflow","Developer workflow",
         ["IDEA","EXPLORE","BUILD","CONTRIBUTE"],["spark","learn","build","branch"])
    wide("the-mergekeepers","The Mergekeepers / six-member core team",
         [f"MEMBER 0{i}" for i in range(1,7)],["people","source","build","learn","branch","spark"])
