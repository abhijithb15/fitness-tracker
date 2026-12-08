# Draws icon-192.png and icon-512.png into the current folder (run by the Pages workflow).
# Design: deep night gradient, a coral-to-amber progress ring (about 80% closed),
# and a white heartbeat line through the middle. Content stays inside the
# maskable safe zone so Android can crop it to a circle or squircle.
import math
from PIL import Image, ImageDraw, ImageFilter


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def icon(n, path):
    s = 4 * n
    top, bot = (58, 26, 52), (16, 8, 16)
    grad = Image.new("RGB", (1, 256))
    for y in range(256):
        grad.putpixel((0, y), lerp(top, bot, y / 255))
    im = grad.resize((s, s), Image.BILINEAR)
    d = ImageDraw.Draw(im)

    cx = cy = s / 2
    R = s * 0.27          # ring centre-line radius (inside the maskable safe zone)
    w = s * 0.085         # ring thickness
    d.ellipse([cx - R - w / 2, cy - R - w / 2, cx + R + w / 2, cy + R + w / 2], outline=(76, 34, 62), width=int(w))

    # gradient arc from -90deg sweeping 290deg
    c0, c1 = (236, 72, 153), (255, 190, 214)
    start, sweep, steps = -90, 290, 600
    for i in range(steps):
        t = i / (steps - 1)
        a = math.radians(start + sweep * t)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        col = lerp(c0, c1, t)
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)

    # music note: a dance icon that reads at small sizes
    nx, ny = cx - 0.045 * s, cy + 0.085 * s
    rx, ry = 0.075 * s, 0.055 * s
    glow = Image.new("L", (s, s), 0)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([nx - rx, ny - ry, nx + rx, ny + ry], fill=120)
    glow = glow.filter(ImageFilter.GaussianBlur(s * 0.025))
    im.paste((255, 120, 170), mask=glow)
    d = ImageDraw.Draw(im)
    d.ellipse([nx - rx, ny - ry, nx + rx, ny + ry], fill=(255, 255, 255))
    sx = nx + rx - 0.012 * s
    top_y = cy - 0.15 * s
    d.line([(sx, ny), (sx, top_y)], fill=(255, 255, 255), width=int(0.028 * s))
    d.polygon([(sx - 0.01 * s, top_y), (sx + 0.1 * s, top_y + 0.07 * s), (sx + 0.09 * s, top_y + 0.13 * s), (sx - 0.01 * s, top_y + 0.07 * s)], fill=(255, 255, 255))

    im.resize((n, n), Image.LANCZOS).save(path)


icon(192, "icon-192.png")
icon(512, "icon-512.png")
