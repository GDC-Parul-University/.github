"""Generate the GDC visual identity as self-contained SVG artwork."""
from math import cos, sin, pi, sqrt
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "identity"
OUT.mkdir(parents=True, exist_ok=True)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def mul(a, n):
    return tuple(x*n for x in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(a):
    return mul(a, 1/sqrt(dot(a, a)))


def rotate(p):
    x, y, z = p
    y, z = y*cos(.62)-z*sin(.62), y*sin(.62)+z*cos(.62)
    x, z = x*cos(-.36)+z*sin(-.36), -x*sin(-.36)+z*cos(-.36)
    return x*cos(-.3)-y*sin(-.3), x*sin(-.3)+y*cos(-.3), z


def center(t):
    r = 1.12 + .43*cos(3*t)
    return (r*cos(2*t), r*sin(2*t), .43*sin(3*t))


def surface(t, v):
    p = center(t)
    tangent = unit(sub(center(t+.001), center(t-.001)))
    side = unit(cross(tangent, (0, 0, 1)))
    normal = unit(cross(tangent, side))
    twist = 1.5*t + .35
    side2 = add(mul(side, cos(twist)), mul(normal, sin(twist)))
    normal2 = add(mul(normal, cos(twist)), mul(side, -sin(twist)))
    # A thin elliptical cross-section gives the band a finished edge.
    return rotate(add(p, add(mul(side2, .24*cos(v)), mul(normal2, .048*sin(v)))))


def ribbon(cx, cy, scale):
    faces = []
    n, m = 240, 20
    light = unit((-.4, -.6, 1))
    for i in range(n):
        for j in range(m):
            t, u = 2*pi*i/n, 2*pi*(i+1)/n
            v, w = 2*pi*j/m, 2*pi*(j+1)/m
            pts = [surface(t,v), surface(u,v), surface(u,w), surface(t,w)]
            normal = unit(cross(sub(pts[1],pts[0]), sub(pts[3],pts[0])))
            lum = .46 + .54*abs(dot(normal, light))
            blend = (sin(2*t-.7)+1)/2
            base = (75+48*blend, 112+105*blend, 250-12*blend)
            color = "#"+"".join(f"{min(255,round(c*lum+14)):02x}" for c in base)
            xy = [(cx+p[0]*scale, cy+p[1]*scale) for p in pts]
            d = "M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in xy)+" Z"
            faces.append((sum(p[2] for p in pts)/4,
                          f'<path d="{d}" fill="{color}" stroke="{color}" stroke-width=".65" stroke-linejoin="round"/>'))
    return "".join(path for _,path in sorted(faces, key=lambda f:f[0]))


def svg(w, h, content, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<title>{title}</title>{content}</svg>')


def save(name, data):
    (OUT / name).write_text(data, encoding="utf-8")


def text(x, y, value, size, color, weight=400, spacing=0):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}">{value}</text>')


def hero(mobile=False):
    w, h = (720, 780) if mobile else (1440, 480)
    defs = ('<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#101525"/>'
            '<stop offset="1" stop-color="#19233c"/></linearGradient>'
            '<radialGradient id="halo"><stop stop-color="#5264a4" stop-opacity=".3"/>'
            '<stop offset="1" stop-color="#5264a4" stop-opacity="0"/></radialGradient></defs>')
    content = defs + f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
    if mobile:
        content += '<ellipse cx="360" cy="515" rx="350" ry="260" fill="url(#halo)"/>'
        content += text(48,65,"GDC  /  PARUL UNIVERSITY",20,"#a9b9ff",700,2)
        content += text(45,145,"Open source,",64,"#f4f6ff",700,-2)
        content += text(45,215,"together.",64,"#f4f6ff",700,-2)
        content += text(48,260,"VADODARA, INDIA",17,"#b3bfd8",400,2)
        content += ribbon(360,530,150)
    else:
        content += '<ellipse cx="1060" cy="245" rx="400" ry="240" fill="url(#halo)"/>'
        content += text(72,90,"GDC  /  PARUL UNIVERSITY",19,"#a9b9ff",700,2)
        content += text(67,207,"Open source,",76,"#f4f6ff",700,-3)
        content += text(67,290,"together.",76,"#f4f6ff",700,-3)
        content += '<path d="M73 337 H118" stroke="#8da1ff" stroke-width="3"/>'
        content += text(73,381,"VADODARA, INDIA",17,"#b3bfd8",400,2)
        content += ribbon(1050,240,139)
    return svg(w,h,content,"GDC Parul University — Open source, together")


ICONS = {
    "source": '<path d="M-12 -8 L-22 0 L-12 8 M12 -8 L22 0 L12 8 M5 -15 L-5 15"/>',
    "build": '<path d="M-22 -6 L0 -18 L22 -6 L0 6 Z M-22 3 L0 15 L22 3 M-22 12 L0 24 L22 12"/>',
    "learn": '<path d="M0 -11 Q-10 -19 -22 -14 V14 Q-10 9 0 17 Q10 9 22 14 V-14 Q10 -19 0 -11 V17"/>',
    "branch": '<path d="M-13 16 V-16 M-13 7 Q13 7 13 -16"/><circle cx="-13" cy="17" r="4"/><circle cx="-13" cy="-17" r="4"/><circle cx="13" cy="-17" r="4"/>',
    "discuss": '<path d="M-21 -15 H21 V10 H-3 L-14 19 V10 H-21 Z M-12 -5 H12 M-12 1 H4"/>',
}


def pillars():
    content = '<rect width="1200" height="280" rx="16" fill="#f3f5fa"/>'
    for i,(kind,label,desc) in enumerate([
        ("source","Open source","Contribute and share"),
        ("build","Build together","Turn ideas into projects"),
        ("learn","Learn together","Exchange knowledge"),
    ]):
        x = 40+i*390
        if i:
            content += f'<path d="M{x-20} 36 V244" stroke="#d5dbe8"/>'
        content += f'<g transform="translate({x+38} 71)"><rect x="-31" y="-31" width="62" height="62" rx="16" fill="#e0e6ff"/>'
        content += f'<g fill="none" stroke="#394fc0" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" transform="scale(.85)">{ICONS[kind]}</g></g>'
        content += text(x+7,155,label,30,"#18213a",700,-.7)
        content += text(x+7,193,desc,20,"#4c5873")
    return svg(1200,280,content,"Open source, build together, learn together")


def workflow():
    content = '<rect width="1200" height="240" rx="16" fill="#f3f5fa"/>'
    content += '<path d="M140 93 H1060" stroke="#c6cfe5" stroke-width="2"/>'
    for i,(label,kind) in enumerate(zip(["Explore","Discuss","Build","Contribute"],["learn","discuss","build","branch"])):
        x = 140+i*306
        content += f'<g transform="translate({x} 93)"><circle r="37" fill="#e0e6ff" stroke="#b9c6f6"/>'
        content += f'<g fill="none" stroke="#394fc0" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" transform="scale(.8)">{ICONS[kind]}</g></g>'
        content += f'<g transform="translate({x} 0)" text-anchor="middle">'
        content += text(0,169,label,22,"#18213a",700) + '</g>'
    return svg(1200,240,content,"Contribution workflow: explore, discuss, build, contribute")


def team():
    content = '<rect width="1200" height="250" rx="16" fill="#151d33"/>'
    for i in range(12):
        content += f'<ellipse cx="1000" cy="125" rx="{65+i*12}" ry="{26+i*6}" transform="rotate(-24 1000 125)" fill="none" stroke="#7188ed" stroke-opacity="{.55-i*.027:.2f}" stroke-width="1.2"/>'
    content += text(52,61,"CORE TEAM",16,"#a9b9ff",700,2)
    content += text(49,135,"The Mergekeepers",49,"#f4f6ff",700,-1.5)
    content += text(52,184,"Six members supporting the community",22,"#b3bfd8")
    return svg(1200,250,content,"The Mergekeepers, GDC Parul University core team")


if __name__ == "__main__":
    save("hero.svg", hero())
    save("hero-mobile.svg", hero(True))
    save("pillars.svg", pillars())
    save("workflow.svg", workflow())
    save("mergekeepers.svg", team())
