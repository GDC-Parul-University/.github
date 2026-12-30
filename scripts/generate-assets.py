"""Generate all GDC Parul University brand assets from master Octocat artwork.

Requires Pillow and NumPy:
    python -m pip install Pillow numpy
"""
from math import cos, pi, sin
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "profile" / "assets" / "sources"
OUT = ROOT / "profile" / "assets"

BG = (13, 17, 23)        # #0d1117 (GitHub dark canvas)
SURFACE = (22, 27, 34)   # #161b22
BORDER = (40, 50, 68)    # #283244
TEXT = (240, 246, 252)   # #f0f6fc
MUTED = (157, 177, 199)  # #9db1c7
CYAN = (86, 212, 221)    # #56d4dd
BLUE = (121, 192, 255)   # #79c0ff
VIOLET = (188, 140, 255) # #bc8cff
GREEN = (63, 185, 80)    # #3fb950
AMBER = (242, 184, 75)   # #f2b84b

S = 2  # 2x supersampling for crisp typography and borders


def load_font(size: float, mono: bool = False, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Load a clean UI or monospace font scaled for supersampling."""
    candidates = (
        ["consolab.ttf" if bold else "consola.ttf", "DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"]
        if mono
        else ["segoeuib.ttf" if bold else "segoeui.ttf", "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    )
    for name in candidates:
        for base in ("C:/Windows/Fonts", "/usr/share/fonts/truetype/dejavu", ""):
            try:
                return ImageFont.truetype(str(Path(base) / name), round(size * S))
            except OSError:
                continue
    return ImageFont.load_default(size=round(size * S))


def new_canvas(w: int, h: int, bg=BG) -> Image.Image:
    return Image.new("RGBA", (w * S, h * S), (*bg, 255))


def feather_mask(w: int, h: int, left: int = 0, right: int = 0, top: int = 0, bottom: int = 0) -> Image.Image:
    """Create a smooth cosine-feathered alpha mask of size (w, h)."""
    mx = np.ones((h, w), dtype=np.float32)
    if left > 0:
        ramp = 0.5 * (1 - np.cos(np.pi * np.linspace(0, 1, left, dtype=np.float32)))
        mx[:, :left] *= ramp[None, :]
    if right > 0:
        ramp = 0.5 * (1 - np.cos(np.pi * np.linspace(1, 0, right, dtype=np.float32)))
        mx[:, -right:] *= ramp[None, :]
    if top > 0:
        ramp = 0.5 * (1 - np.cos(np.pi * np.linspace(0, 1, top, dtype=np.float32)))
        mx[:top, :] *= ramp[:, None]
    if bottom > 0:
        ramp = 0.5 * (1 - np.cos(np.pi * np.linspace(1, 0, bottom, dtype=np.float32)))
        mx[-bottom:, :] *= ramp[:, None]
    return Image.fromarray((mx * 255).astype(np.uint8), mode="L")


def radial_mask(w: int, h: int, inner: float = 0.68, outer: float = 0.98) -> Image.Image:
    """Smooth radial alpha fade so square artwork floats cleanly inside cards."""
    yy, xx = np.ogrid[:h, :w]
    nx = (xx - w / 2) / (w / 2)
    ny = (yy - h / 2) / (h / 2)
    r = np.sqrt(nx * nx + ny * ny)
    t = np.clip((r - inner) / (outer - inner), 0.0, 1.0)
    alpha = 0.5 * (1 + np.cos(np.pi * t))
    return Image.fromarray((alpha * 255).astype(np.uint8), mode="L")


def paste_art(canvas: Image.Image, src_name: str, box: tuple[int, int, int, int],
              feather=(0, 0, 0, 0), radial: bool = False) -> None:
    """Resize source artwork to (w, h) at 2x scale and alpha-composite at (x, y)."""
    x, y, w, h = box
    art = Image.open(SRC / src_name).convert("RGBA").resize((w * S, h * S), Image.Resampling.LANCZOS)
    if radial:
        mask = radial_mask(w * S, h * S)
    else:
        mask = feather_mask(w * S, h * S, *(f * S for f in feather))
    art.putalpha(mask)
    canvas.alpha_composite(art, (x * S, y * S))


def draw_pill(draw: ImageDraw.ImageDraw, x: int, y: int, label: str, dot_color=CYAN,
              center: bool = False, pad_x: int = 14, pad_y: int = 8, font_size: int = 13,
              fill=SURFACE, outline=BORDER, text_color=TEXT) -> tuple[int, int, int, int]:
    """Draw a rounded monospace badge pill with an optional leading status dot."""
    fnt = load_font(font_size, mono=True, bold=True)
    bbox = draw.textbbox((0, 0), label, font=fnt)
    tw = (bbox[2] - bbox[0]) / S
    th = (bbox[3] - bbox[1]) / S
    dot_space = 16 if dot_color is not None else 0
    pw = round(tw + pad_x * 2 + dot_space)
    ph = round(th + pad_y * 2 + 2)
    x0 = round(x - pw / 2) if center else x
    y0 = y
    draw.rounded_rectangle(
        (x0 * S, y0 * S, (x0 + pw) * S, (y0 + ph) * S),
        radius=round(ph / 2 * S),
        fill=(*fill, 235),
        outline=(*outline, 255),
        width=max(1, round(1.2 * S)),
    )
    tx = x0 + pad_x
    if dot_color is not None:
        r = 4
        cy = y0 + ph / 2
        cx = tx + r
        draw.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=(*dot_color, 255))
        tx += dot_space
    draw.text((tx * S, (y0 + ph / 2) * S), label, font=fnt, fill=(*text_color, 255), anchor="lm")
    return x0, y0, pw, ph


def draw_text(draw: ImageDraw.ImageDraw, x: int, y: int, value: str, size: float,
              color=TEXT, bold: bool = False, mono: bool = False, anchor: str = "lt") -> None:
    draw.text((x * S, y * S), value, font=load_font(size, mono=mono, bold=bold),
              fill=(*color, 255), anchor=anchor)


def finish_card(canvas: Image.Image, w: int, h: int, radius: int = 20, border=BORDER) -> Image.Image:
    """Apply rounded card frame border and downsample cleanly to (w, h) RGB."""
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle(
        (1 * S, 1 * S, (w - 1) * S, (h - 1) * S),
        radius=radius * S,
        outline=(*border, 255),
        width=max(1, round(1.5 * S)),
    )
    out = canvas.resize((w, h), Image.Resampling.LANCZOS).convert("RGB")
    return out


def save_jpg(im: Image.Image, name: str) -> None:
    im.save(OUT / f"{name}.jpg", quality=94, subsampling=0, optimize=True)


def save_gif(frames: list[Image.Image], name: str, duration: int = 120) -> None:
    target_w = min(frames[0].width, 1080)
    target_h = round(frames[0].height * (target_w / frames[0].width))
    qframes = [
        f.resize((target_w, target_h), Image.Resampling.LANCZOS)
         .quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        for f in frames
    ]
    qframes[0].save(
        OUT / f"{name}.gif",
        save_all=True,
        append_images=qframes[1:],
        duration=duration,
        loop=0,
        optimize=True,
        disposal=2,
    )


def build_hero_desktop(t: float | None = None) -> Image.Image:
    w, h = 1440, 580
    c = new_canvas(w, h)
    paste_art(c, "hero-desktop.jpg", (409, 0, 1031, 580), feather=(240, 0, 0, 0))
    d = ImageDraw.Draw(c)

    if t is not None:
        # Subtle twinkling star field & pulsing network glow
        stars = [(115, 72), (240, 55), (360, 128), (470, 82), (565, 195), (410, 495), (175, 510)]
        for idx, (sx, sy) in enumerate(stars):
            pulse = 0.35 + 0.65 * (0.5 + 0.5 * sin(2 * pi * (t + idx * 0.17)))
            r = 1.6 + 1.2 * pulse
            alpha = int(180 * pulse)
            d.ellipse(((sx - r) * S, (sy - r) * S, (sx + r) * S, (sy + r) * S), fill=(180, 220, 255, alpha))
        # Subtle beacon pulse over India on the globe
        bx, by = 1109, 344
        ring = 6 + 18 * t
        ring_a = int(150 * (1 - t))
        d.ellipse(((bx - ring) * S, (by - ring) * S, (bx + ring) * S, (by + ring) * S),
                  outline=(86, 212, 221, ring_a), width=2 * S)

    draw_pill(d, 74, 88, "GDC  ·  PARUL UNIVERSITY", dot_color=CYAN)
    draw_text(d, 72, 158, "Open source,", 66, TEXT, bold=True)
    draw_text(d, 72, 234, "together.", 66, BLUE, bold=True)

    # Gradient-like accent bar
    d.rounded_rectangle((74 * S, 328 * S, 134 * S, 332 * S), radius=2 * S, fill=(*CYAN, 255))
    d.rounded_rectangle((138 * S, 328 * S, 166 * S, 332 * S), radius=2 * S, fill=(*VIOLET, 255))

    draw_text(d, 74, 354, "GitHub Developer Community", 22, TEXT, bold=False)
    draw_text(d, 74, 388, "Vadodara, Gujarat · India", 19, MUTED, bold=False)

    px = 74
    for label, color in [("OPEN SOURCE", CYAN), ("BUILD", GREEN), ("LEARN", VIOLET)]:
        _, _, pw, _ = draw_pill(d, px, 456, label, dot_color=color, font_size=12, pad_x=13, pad_y=7)
        px += pw + 12

    return finish_card(c, w, h)


def build_hero_mobile(t: float | None = None) -> Image.Image:
    w, h = 800, 880
    c = new_canvas(w, h)
    paste_art(c, "hero-mobile.jpg", (0, 80, 800, 800), feather=(0, 0, 120, 0))
    d = ImageDraw.Draw(c)

    if t is not None:
        stars = [(95, 95), (195, 58), (620, 68), (710, 112), (140, 290), (665, 285)]
        for idx, (sx, sy) in enumerate(stars):
            pulse = 0.35 + 0.65 * (0.5 + 0.5 * sin(2 * pi * (t + idx * 0.21)))
            r = 1.6 + 1.2 * pulse
            d.ellipse(((sx - r) * S, (sy - r) * S, (sx + r) * S, (sy + r) * S),
                      fill=(180, 220, 255, int(180 * pulse)))

    draw_pill(d, w // 2, 46, "GDC  ·  PARUL UNIVERSITY", dot_color=CYAN, center=True, font_size=13)
    draw_text(d, w // 2, 108, "Open source,", 58, TEXT, bold=True, anchor="mt")
    draw_text(d, w // 2, 174, "together.", 58, BLUE, bold=True, anchor="mt")
    draw_text(d, w // 2, 254, "GitHub Developer Community · Vadodara, India", 19, MUTED, anchor="mt")

    return finish_card(c, w, h)


def build_pillar_card(filename: str, src_name: str, badge: str, title: str,
                      subtitle: str, accent: tuple[int, int, int]) -> None:
    w, h = 600, 720
    c = new_canvas(w, h, bg=BG)
    paste_art(c, src_name, (55, 48, 490, 490), radial=True)
    d = ImageDraw.Draw(c)
    draw_pill(d, 34, 34, badge, dot_color=accent, font_size=12)
    d.line([(34 * S, 558 * S), ((w - 34) * S, 558 * S)], fill=(*BORDER, 255), width=S)
    draw_text(d, 34, 582, title, 32, TEXT, bold=True)
    draw_text(d, 34, 632, subtitle, 18, MUTED)
    save_jpg(finish_card(c, w, h), filename)


def build_pillars_banner() -> None:
    w, h = 1440, 560
    c = new_canvas(w, h)
    d = ImageDraw.Draw(c)

    items = [
        ("pillar-open-source.jpg", "01 · OPEN SOURCE", "Open source", "Explore repositories & ship PRs", CYAN),
        ("pillar-build-together.jpg", "02 · BUILD TOGETHER", "Build together", "Turn ideas into working software", GREEN),
        ("pillar-learn-together.jpg", "03 · LEARN TOGETHER", "Learn together", "Exchange knowledge & workflows", VIOLET),
    ]
    margin = 36
    gap = 24
    card_w = (w - margin * 2 - gap * 2) // 3  # 440
    card_h = h - margin * 2                  # 488

    for idx, (src_name, badge, title, desc, accent) in enumerate(items):
        cx = margin + idx * (card_w + gap)
        cy = margin
        d.rounded_rectangle(
            (cx * S, cy * S, (cx + card_w) * S, (cy + card_h) * S),
            radius=18 * S, fill=(17, 23, 33, 255), outline=(*BORDER, 255), width=S
        )
        art_size = 310
        paste_art(c, src_name, (cx + (card_w - art_size) // 2, cy + 44, art_size, art_size), radial=True)
        d = ImageDraw.Draw(c)
        draw_pill(d, cx + 24, cy + 22, badge, dot_color=accent, font_size=12, pad_x=12, pad_y=6)
        d.line([( (cx + 24) * S, (cy + 362) * S), ((cx + card_w - 24) * S, (cy + 362) * S)],
               fill=(*BORDER, 255), width=S)
        draw_text(d, cx + 24, cy + 384, title, 28, TEXT, bold=True)
        draw_text(d, cx + 24, cy + 428, desc, 17, MUTED)

    save_jpg(finish_card(c, w, h), "pillars")


def build_mergekeepers() -> None:
    w, h = 1344, 756
    c = new_canvas(w, h)
    paste_art(c, "mergekeepers.jpg", (0, 0, w, h), feather=(24, 24, 24, 24))
    d = ImageDraw.Draw(c)

    draw_pill(d, w // 2, 44, "CORE TEAM  ·  GDC PARUL UNIVERSITY", dot_color=VIOLET, center=True, font_size=13)
    draw_text(d, w // 2, 102, "The Mergekeepers", 54, TEXT, bold=True, anchor="mt")
    draw_text(d, w // 2, 172, "Six maintainers stewarding repositories, code reviews, and community sprints",
              20, MUTED, anchor="mt")

    roles = [
        ("EXPLORATION", BLUE),
        ("CODE REVIEW", AMBER),
        ("SYSTEMS", VIOLET),
        ("RESEARCH", GREEN),
        ("ARCHITECTURE", CYAN),
        ("DEVOPS", BLUE),
    ]
    centers = [140, 345, 550, 783, 998, 1208]
    for cx, (label, color) in zip(centers, roles):
        draw_pill(d, cx, 678, label, dot_color=color, center=True, font_size=11, pad_x=11, pad_y=6)

    save_jpg(finish_card(c, w, h), "the-mergekeepers")


def build_workflow() -> None:
    w, h = 1344, 756
    c = new_canvas(w, h)
    paste_art(c, "workflow.jpg", (0, 0, w, h), feather=(24, 24, 24, 24))
    d = ImageDraw.Draw(c)

    draw_pill(d, w // 2, 42, "CONTRIBUTION WORKFLOW", dot_color=CYAN, center=True, font_size=13)
    draw_text(d, w // 2, 98, "From first issue to merged PR", 50, TEXT, bold=True, anchor="mt")
    draw_text(d, w // 2, 166, "A clear, welcoming path for every open-source contributor", 20, MUTED, anchor="mt")

    steps = [
        ("01 · EXPLORE", "Find an open repo", CYAN),
        ("02 · DISCUSS", "Align on issues", BLUE),
        ("03 · BUILD", "Write & test code", VIOLET),
        ("04 · CONTRIBUTE", "Open a pull request", GREEN),
    ]
    centers = [201, 512, 828, 1144]
    for cx, (tag, desc, color) in zip(centers, steps):
        draw_pill(d, cx, 618, tag, dot_color=color, center=True, font_size=12, pad_x=12, pad_y=6)
        draw_text(d, cx, 668, desc, 16, MUTED, anchor="mt")

    save_jpg(finish_card(c, w, h), "developer-workflow")


def build_collaboration(t: float | None = None) -> Image.Image:
    w, h = 1344, 756
    c = new_canvas(w, h)
    paste_art(c, "collaboration.jpg", (0, 0, w, h), feather=(24, 24, 24, 24))
    d = ImageDraw.Draw(c)

    if t is not None:
        # Gentle animated pulse on the central holographic branch node
        nx, ny = 594, 344
        ring = 10 + 22 * t
        d.ellipse(((nx - ring) * S, (ny - ring) * S, (nx + ring) * S, (ny + ring) * S),
                  outline=(86, 212, 221, int(180 * (1 - t))), width=2 * S)

    draw_pill(d, w // 2, 38, "COMMUNITY COLLABORATION", dot_color=GREEN, center=True, font_size=13)
    draw_text(d, w // 2, 92, "Code, review, and ship as a team", 46, TEXT, bold=True, anchor="mt")
    draw_text(d, w // 2, 156, "Students, builders, and mentors working together in the open", 19, MUTED, anchor="mt")

    return finish_card(c, w, h)


def build_first_contribution(t: float | None = None) -> Image.Image:
    w, h = 1344, 560
    c = new_canvas(w, h)
    paste_art(c, "first-contribution.jpg", (760, 0, 560, 560), feather=(180, 32, 32, 32))
    d = ImageDraw.Draw(c)

    if t is not None:
        # Subtle animated pull-request badge pulse
        px, py = 1196, 114
        ring = 28 + 18 * t
        d.rounded_rectangle(((px - ring) * S, (py - ring) * S, (px + ring) * S, (py + ring) * S),
                            radius=14 * S, outline=(86, 212, 221, int(140 * (1 - t))), width=2 * S)

    draw_pill(d, 72, 68, "FIRST CONTRIBUTION", dot_color=GREEN, font_size=13)
    draw_text(d, 70, 134, "Launch your", 54, TEXT, bold=True)
    draw_text(d, 70, 200, "first pull request.", 54, CYAN, bold=True)
    draw_text(d, 72, 282, "Every great open-source journey starts with one small commit.", 20, MUTED)

    chips = [
        ("01  Fork & clone repo", BLUE),
        ("02  Pick a starter issue", CYAN),
        ("03  Branch & commit", VIOLET),
        ("04  Open a pull request", GREEN),
    ]
    for idx, (label, color) in enumerate(chips):
        col = idx % 2
        row = idx // 2
        draw_pill(d, 72 + col * 276, 356 + row * 56, label, dot_color=color, font_size=13, pad_x=14, pad_y=8)

    return finish_card(c, w, h)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # Static hero & mobile hero
    save_jpg(build_hero_desktop(), "gdc-hero")
    save_jpg(build_hero_mobile(), "gdc-hero-mobile")

    # Animated hero & mobile hero GIFs (16 frames)
    save_gif([build_hero_desktop(i / 16) for i in range(16)], "gdc-hero", duration=110)
    save_gif([build_hero_mobile(i / 16) for i in range(16)], "gdc-hero-mobile", duration=110)

    # Individual pillars + unified pillars banner
    build_pillar_card("open-source", "pillar-open-source.jpg", "01 / OPEN SOURCE",
                      "Open Source", "Explore repositories & ship real PRs", CYAN)
    build_pillar_card("build-together", "pillar-build-together.jpg", "02 / BUILD TOGETHER",
                      "Build Together", "Turn ideas into working software", GREEN)
    build_pillar_card("learn-together", "pillar-learn-together.jpg", "03 / LEARN TOGETHER",
                      "Learn Together", "Exchange knowledge & workflows", VIOLET)
    build_pillars_banner()

    # Core team & workflow
    build_mergekeepers()
    build_workflow()

    # Collaboration & First contribution (static + animated)
    save_jpg(build_collaboration(), "community-collaboration")
    save_gif([build_collaboration(i / 12) for i in range(12)], "community-collaboration", duration=120)

    save_jpg(build_first_contribution(), "first-contribution")
    save_gif([build_first_contribution(i / 12) for i in range(12)], "first-contribution", duration=120)

    print("Generated all assets in", OUT)


if __name__ == "__main__":
    main()
