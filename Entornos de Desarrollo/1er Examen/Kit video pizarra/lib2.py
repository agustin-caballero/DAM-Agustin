# -*- coding: utf-8 -*-
"""Biblioteca v2 de dibujos para la pizarra (contorno primero, luego se colorea)."""
import math
from whiteboard2 import *

# ───────── estructura del guion ─────────
_TAG = [None]

def N(tpl, draw):
    """Paso de narración. {mostrado|pronunciado}; en draw, '@palabra' sincroniza lo que sigue con esa palabra."""
    return dict(tpl=tpl, draw=list(draw))

def S(chapter, *chunks):
    if chapter:
        _TAG[0] = chapter
    st = []
    if _TAG[0] and _TAG[0] != "Introducción":
        st.append(T(_TAG[0], 1810, 62, 28, GRAY, bold=False, align="right"))
    return dict(chapter=chapter, chunks=list(chunks), static=st)

# ───────── básicos ─────────
def underline(x0, x1, y, color=INK, width=7):
    return P(bez((x0, y), (x0 + (x1 - x0) * 0.3, y + 10), (x0 + (x1 - x0) * 0.7, y - 6), (x1, y + 4)), color, width)

def header(s, color=BLUE, size=78, x=110, y=140):
    return [T(s, x, y, size, color), underline(x, x + tw(s, size) + 10, y + 28, color)]

def box(x, y, w, h, color=INK, fill=None, alpha=0.16, width=6, r=16):
    els = [P(rect_pts(x, y, w, h, r), color, width)]
    if fill:
        els.append(FILL(rect_pts(x, y, w, h, r), fill, alpha))
    return els

def lbox(x, y, w, h, title, color=INK, fill=None, sub=None, ts=46, ss=34, subcolor=INK):
    els = box(x, y, w, h, INK if fill else color, fill)
    subl = sub.split("\n") if sub else []
    total = ts + len(subl) * ss * 1.3
    ty = y + (h - total) / 2 + ts * 0.82
    els.append(T(title, x + w / 2, ty, ts, color, center=True))
    for i, s in enumerate(subl):
        els.append(T(s, x + w / 2, ty + (i + 1) * ss * 1.3, ss, subcolor, bold=False, center=True))
    return els

def bullet_list(items, x, y, size=40, color=INK, dot=None, gap=None):
    gap = gap or size * 1.45
    els = []
    for i, s in enumerate(items):
        yy = y + i * gap
        els += [P(circle_pts(x, yy - size * 0.3, 7, n=16), dot or color, 5, amp=0.3, w=0.1), T(s, x + 26, yy, size, color)]
    return els

def pill(x, y, w, h, s, color, size=34):
    return [P(rect_pts(x, y, w, h, h / 2), color, 5), FILL(rect_pts(x, y, w, h, h / 2), color, 0.18),
            T(s, x + w / 2, y + h / 2 + size * 0.35, size, color, center=True)]

def circled(cx, cy, rx, ry, color=RED):
    return P(ellipse_pts(cx, cy, rx, ry, -100, 345), color, 5)

def doc(x, y, w, h, lines=4, color=INK, line_color=GRAY, fill=None):
    f = min(50, w * 0.25)
    outline = [(x, y), (x + w - f, y), (x + w, y + f), (x + w, y + h), (x, y + h), (x, y)]
    els = [P(outline, color), P([(x + w - f, y), (x + w - f, y + f), (x + w, y + f)], color, 5, w=0.3)]
    if fill:
        els.append(FILL(outline, fill, 0.18))
    for i in range(lines):
        ly = y + 70 + i * (h - 110) / max(1, lines - 1)
        lw = w * (0.55 + 0.25 * ((i * 37) % 3) / 2)
        els.append(P([(x + 30, ly), (x + 30 + lw - 30, ly)], line_color, 5, amp=1, w=0.4))
    return els

def gear(cx, cy, r, teeth=8, color=INK):
    pts = []
    for i in range(teeth * 4 + 1):
        a = 2 * math.pi * i / (teeth * 4)
        rr = r if (i % 4) in (0, 1) else r * 0.78
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return [P(pts, color, 5), P(circle_pts(cx, cy, r * 0.28), color, 4, w=0.3)]

def monitor(x, y, w, h, color=INK, width=6, fill=None):
    els = [P(rect_pts(x, y, w, h, 12), color, width)]
    if fill:
        els.append(FILL(rect_pts(x, y, w, h, 12), fill, 0.15))
    els += [P([(x + w / 2, y + h), (x + w / 2, y + h + h * 0.2)], color, width, w=0.3),
            P([(x + w / 2 - w * 0.22, y + h * 1.22), (x + w / 2 + w * 0.22, y + h * 1.22)], color, width, w=0.3)]
    return els

def book(cx, y, half=180, h=200, color=BLUE):
    L = bez((cx, y + 25), (cx - half * 0.4, y - 8), (cx - half * 0.8, y - 8), (cx - half, y + 8))
    L += [(cx - half, y + h)] + bez((cx - half, y + h), (cx - half * 0.7, y + h - 20), (cx - half * 0.3, y + h - 16), (cx, y + h + 16))[1:]
    R = [(2 * cx - x, yy) for x, yy in L]
    els = [P(L + [(cx, y + 25)]), P(R), P([(cx, y + 25), (cx, y + h + 16)], INK, 5, w=0.3),
           FILL(L + [(cx, y + 25)], color, 0.15), FILL(R + [(cx, y + 25)], color, 0.15)]
    for i in range(3):
        yy = y + 60 + i * 38
        els += [P([(cx - half + 35, yy), (cx - 30, yy + 6)], GRAY, 4, w=0.2), P([(cx + 30, yy + 6), (cx + half - 35, yy)], GRAY, 4, w=0.2)]
    return els

def person(cx, cy, s=1.0, color=INK, width=6):
    r = 34 * s
    return [P(circle_pts(cx, cy, r), color, width),
            P(bez((cx - 62 * s, cy + 125 * s), (cx - 55 * s, cy + 45 * s), (cx + 55 * s, cy + 45 * s), (cx + 62 * s, cy + 125 * s)), color, width)]

def bubble(x, y, w, h, s, color=INK, size=36, tail="left"):
    pts = rect_pts(x, y, w, h, 24)
    tl = [(x + 40, y + h), (x + 20, y + h + 36), (x + 80, y + h)] if tail == "left" else [(x + w - 80, y + h), (x + w - 20, y + h + 36), (x + w - 40, y + h)]
    els = [P(pts, color, 5), P(tl, color, 5, w=0.2)]
    if s:
        els.append(T(s, x + w / 2, y + h / 2 + size * 0.35, size, color, center=True))
    return els

def check(x, y, s=1.0, color=GREEN):
    return P([(x, y), (x + 22 * s, y + 24 * s), (x + 60 * s, y - 24 * s)], color, 8, amp=0.5, w=0.2)

def cross(x, y, s=1.0, color=RED):
    return [P([(x, y), (x + 50 * s, y + 50 * s)], color, 8, amp=0.4, w=0.15), P([(x + 50 * s, y), (x, y + 50 * s)], color, 8, amp=0.4, w=0.15)]

def warn(x, y, s=1.0, color=RED):
    return [P([(x, y + 80 * s), (x + 46 * s, y), (x + 92 * s, y + 80 * s), (x, y + 80 * s)], color, 6),
            T("!", x + 46 * s, y + 70 * s, int(56 * s), color, center=True)]

def cylinder(x, y, w, h, color=INK, fill=None):
    els = [P(ellipse_pts(x + w / 2, y, w / 2, 18), color, 5),
           P([(x, y), (x, y + h)], color, 5, w=0.2), P([(x + w, y), (x + w, y + h)], color, 5, w=0.2),
           P(ellipse_pts(x + w / 2, y + h, w / 2, 18, 0, 180), color, 5)]
    if fill:
        els.append(FILL([(x, y), (x + w, y)] + ellipse_pts(x + w / 2, y + h, w / 2, 18, 0, 180), fill, 0.18))
    return els

def bug(cx, cy, s=1.0, color=RED):
    els = [P(ellipse_pts(cx, cy, 34 * s, 46 * s), color, 6), P(circle_pts(cx, cy - 58 * s, 18 * s), color, 5)]
    for k in (-1, 1):
        for dy in (-20, 0, 20):
            els.append(P([(cx + k * 32 * s, cy + dy * s), (cx + k * 62 * s, cy + (dy - 10) * s)], color, 4, w=0.08))
    return els

def chain(cx, cy, s=1.0, color=INK):
    return [P(ellipse_pts(cx - 26 * s, cy, 40 * s, 22 * s), color, 6), P(ellipse_pts(cx + 26 * s, cy, 40 * s, 22 * s), color, 6)]

def window(x, y, w, h, color=INK, fill=None):
    els = box(x, y, w, h, color, fill)
    els.append(P([(x, y + 40), (x + w, y + 40)], color, 5, w=0.2))
    for i in range(3):
        els.append(P(circle_pts(x + 25 + i * 26, y + 20, 7, n=14), color, 4, amp=0.2, w=0.05))
    return els

def flow(items, y, h=170, x0=110, x1=1810, gap=70, color=INK, fill=None, ts=40, ss=30):
    n = len(items)
    w = (x1 - x0 - gap * (n - 1)) / n
    groups = []
    for i, it in enumerate(items):
        title, sub = it if isinstance(it, tuple) else (it, None)
        x = x0 + i * (w + gap)
        g = []
        if i:
            g += arrow((x - gap + 10, y + h / 2), (x - 10, y + h / 2))
        g += lbox(x, y, w, h, title, color, fill, sub, ts, ss)
        groups.append(g)
    return groups

def cycle(cx, cy, R, names, color=ORANGE, r=88, size=34):
    k = len(names)
    angs = [-90 + 360 * i / k for i in range(k)]
    groups = []
    for i, a in enumerate(angs):
        nx, ny = cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))
        g = [P(circle_pts(nx, ny, r), color, 6), T(names[i], nx, ny + size * 0.35, size, INK, center=True)]
        step = 360 / k
        off = math.degrees(r / R) + 6
        arc = P(circle_pts(cx, cy, R, a + off, step - 2 * off, 30), INK, 5)
        g += [arc] + head(arc["pts"], INK, 5, 22)
        groups.append(g)
    return groups

def stick_actor(cx, cy, s=1.0, color=INK):
    return [P(circle_pts(cx, cy, 16 * s), color, 4), P([(cx, cy + 16 * s), (cx, cy + 60 * s)], color, 4, w=0.1),
            P([(cx - 26 * s, cy + 32 * s), (cx + 26 * s, cy + 32 * s)], color, 4, w=0.1),
            P([(cx - 22 * s, cy + 95 * s), (cx, cy + 60 * s), (cx + 22 * s, cy + 95 * s)], color, 4, w=0.1)]

def umbrella(cx, cy, R, color=TEAL):
    canopy = ellipse_pts(cx, cy, R, R * 0.55, 180, 180)
    scallops = []
    n = 6
    for i in range(n):
        x0 = cx + R - 2 * R * i / n
        scallops += ellipse_pts(x0 - R / n, cy, R / n, 26, 0, 180, 12)
    return [P(canopy, color, 6), P(scallops, color, 5), FILL(canopy + scallops, color, 0.18),
            P([(cx, cy - R * 0.55), (cx, cy - R * 0.55 - 25)], color, 6, w=0.1),
            P([(cx, cy), (cx, cy + 170)] + ellipse_pts(cx - 22, cy + 170, 22, 22, 0, 180, 12), color, 6)]

def toolbox(x, y, w, h, color=ORANGE):
    return [P(rect_pts(x, y, w, h, 12), color, 6), FILL(rect_pts(x, y, w, h, 12), color, 0.18),
            P([(x, y + h * 0.3), (x + w, y + h * 0.3)], color, 5, w=0.2),
            P([(x + w * 0.35, y), (x + w * 0.35, y - 40), (x + w * 0.65, y - 40), (x + w * 0.65, y)], color, 6, w=0.3)]

def stairs(names, x0, y0, dx=150, dy=118, bw=300, bh=86, color=TEAL):
    groups = []
    for i, nm in enumerate(names):
        x, y = x0 + i * dx, y0 + i * dy
        g = [P(rect_pts(x, y, bw, bh, 16), INK, 5), FILL(rect_pts(x, y, bw, bh, 16), color, 0.12 + 0.05 * i),
             T(nm, x + bw / 2, y + bh / 2 + 13, 36, INK, center=True)]
        if i + 1 < len(names):
            g += [P([(x + bw, y + bh / 2), (x + bw + 36, y + bh / 2)], color, 4, w=0.1),
                  P([(x + bw + 36, y + bh / 2), (x + bw + 36, y + dy - 6)], color, 4, w=0.1)]
            g += head([(x + bw + 36, y + bh / 2)] * 5 + [(x + bw + 36, y + dy - 6)], color, 4, 18)
        groups.append(g)
    return groups

def spiral(cx, cy, R, color=TEAL):
    els = [P([(cx - R, cy), (cx + R, cy)], GRAY, 3, w=0.2), P([(cx, cy - R), (cx, cy + R)], GRAY, 3, w=0.2)]
    pts = []
    for k in range(0, 600):
        th = k / 600 * 6 * math.pi
        r = 10 + (R - 30) * th / (6 * math.pi)
        pts.append((cx - r * math.cos(th), cy - r * math.sin(th)))
    sp = P(pts, color, 6, amp=0.8)
    return els + [sp] + head(sp["pts"], color, 6)

def keycap(x, y, s, w=None, size=34):
    w = w or max(70, tw(s, size) + 40)
    return [P(rect_pts(x, y, w, 70, 12), INK, 5), P(rect_pts(x + 6, y + 6, w - 12, 50, 8), GRAY, 3, w=0.1),
            T(s, x + w / 2, y + 44, size, INK, center=True)], w

def cup(x, y, color=RED):
    body = [(x, y)] + bez((x, y), (x + 5, y + 130), (x + 30, y + 150), (x + 80, y + 155)) + bez((x + 80, y + 155), (x + 130, y + 150), (x + 155, y + 130), (x + 160, y))[1:]
    return [P(body), P(ellipse_pts(x + 80, y, 80, 16)), FILL(body + [(x, y)], color, 0.2),
            P(circle_pts(x + 172, y + 65, 38, -70, 160), INK, 6, w=0.3),
            P(bez((x + 40, y - 30), (x + 20, y - 60), (x + 60, y - 80), (x + 42, y - 110)), GRAY, 4, w=0.2),
            P(bez((x + 90, y - 35), (x + 70, y - 65), (x + 110, y - 85), (x + 92, y - 120)), GRAY, 4, w=0.2)]

def house(x, y, w, h, color=INK):
    return [P([(x, y + h * 0.4), (x + w / 2, y), (x + w, y + h * 0.4)], color, 6), P(rect_pts(x + w * 0.1, y + h * 0.4, w * 0.8, h * 0.6, 6), color, 6),
            P(rect_pts(x + w * 0.42, y + h * 0.65, w * 0.16, h * 0.35, 4), color, 5, w=0.2)]

def package(x, y, s=1.0, color=ORANGE):
    w, h = 170 * s, 130 * s
    return [P(rect_pts(x, y, w, h, 8), INK, 6), FILL(rect_pts(x, y, w, h, 8), color, 0.2),
            P([(x + w / 2, y), (x + w / 2, y + h)], color, 5, w=0.2), P([(x, y + h * 0.3), (x + w, y + h * 0.3)], color, 5, w=0.2)]

def wrench(x, y, s=1.0, color=INK):
    return [P([(x, y + 90 * s), (x + 70 * s, y + 20 * s)], color, 12, w=0.2), P(circle_pts(x + 82 * s, y + 8 * s, 26 * s, 120, 270, 30), color, 7)]

def star(cx, cy, r, color=YELLOW):
    pts = [(cx + (r if i % 2 == 0 else r * 0.45) * math.cos(math.radians(-90 + 36 * i)), cy + (r if i % 2 == 0 else r * 0.45) * math.sin(math.radians(-90 + 36 * i))) for i in range(11)]
    return [P(pts, INK, 5), FILL(pts, color, 0.45)]

def flag(x, y, color=RED):
    tri = [(x, y - 90), (x + 50, y - 75), (x, y - 60)]
    return [P([(x, y), (x, y - 90)], INK, 5, w=0.1), P(tri, color, 4, w=0.1), FILL(tri, color, 0.6)]

# ───────── iconos nuevos ─────────
def keyboard(x, y, w=240, h=96, color=INK):
    els = [P(rect_pts(x, y, w, h, 12), color, 5)]
    kw = (w - 28) / 7
    for r in range(2):
        yy = y + 14 + r * 26
        for c in range(7):
            els.append(P(rect_pts(x + 14 + c * kw, yy, kw - 6, 18, 4), GRAY, 3, amp=0.3, w=0.05))
    els.append(P(rect_pts(x + w * 0.25, y + 66, w * 0.5, 18, 4), GRAY, 3, amp=0.3, w=0.08))
    return els

def mouse(cx, cy, s=1.0, color=INK):
    return [P(rect_pts(cx - 32 * s, cy - 48 * s, 64 * s, 96 * s, 30 * s), color, 5), P([(cx, cy - 48 * s), (cx, cy - 12 * s)], color, 4, w=0.1),
            P(bez((cx, cy - 48 * s), (cx + 5, cy - 80 * s), (cx + 40 * s, cy - 70 * s), (cx + 50 * s, cy - 100 * s)), color, 4, w=0.2)]

def netcard(x, y, w=200, h=110, color=INK):
    els = [P(rect_pts(x, y, w, h, 8), color, 5), P(rect_pts(x + 20, y + 22, 60, 50, 6), color, 4, w=0.2)]
    for i in range(6):
        els.append(P([(x + 20 + i * 28, y + h), (x + 20 + i * 28, y + h + 18)], color, 4, amp=0.2, w=0.05))
    els.append(P(rect_pts(x + w - 70, y + 30, 50, 40, 4), color, 4, w=0.15))
    return els

def power(cx, cy, r=34, color=RED):
    return [P(circle_pts(cx, cy, r, -60, 300, 40), color, 6), P([(cx, cy - r - 8), (cx, cy - 4)], color, 6, w=0.1)]

def recipe(x, y, w, h, lines_txt, color=INK, size=32):
    els = [P(rect_pts(x, y, w, h, 10), color, 5), FILL(rect_pts(x, y, w, h, 10), YELLOW, 0.22)]
    for i, s in enumerate(lines_txt):
        els.append(T(s, x + 24, y + 56 + i * (size * 1.5), size, INK, bold=False, font=MONO))
    return els

def tree(nodes, edges, color=BLUE, bw=70, bh=56, size=32):
    """nodes: {nombre: (cx, cy)}; edges: [(a, b)]"""
    els = []
    for n, (cx, cy) in nodes.items():
        els += [P(rect_pts(cx - bw / 2, cy - bh / 2, bw, bh, 8), color, 5), T(n, cx, cy + size * 0.35, size, INK, center=True)]
    for a, b in edges:
        (ax, ay), (bx, by) = nodes[a], nodes[b]
        els += arrow((ax, ay + bh / 2 + 4), (bx, by - bh / 2 - 6), 0, INK, 4, 16)
    return els

def class_card(x, y, w, name, attrs, methods, color=BLUE, size=32):
    lh = size * 1.35
    h1 = size * 1.6; h2 = lh * len(attrs) + 16; h3 = lh * len(methods) + 16
    h = h1 + h2 + h3
    els = [P(rect_pts(x, y, w, h, 10), INK, 5), FILL(rect_pts(x, y, w, h, 10), color, 0.14),
           P([(x, y + h1), (x + w, y + h1)], INK, 4, w=0.2), P([(x, y + h1 + h2), (x + w, y + h1 + h2)], INK, 4, w=0.2),
           T(name, x + w / 2, y + h1 * 0.72, size + 4, color, center=True)]
    for i, a in enumerate(attrs):
        els.append(T(a, x + 18, y + h1 + 8 + lh * (i + 0.8), size, INK, bold=False))
    for i, m in enumerate(methods):
        els.append(T(m, x + 18, y + h1 + h2 + 8 + lh * (i + 0.8), size, INK, bold=False))
    return els, h

def cursor_click(x, y, s=1.0, color=INK):
    pts = [(x, y), (x, y + 80 * s), (x + 20 * s, y + 62 * s), (x + 34 * s, y + 92 * s), (x + 46 * s, y + 86 * s), (x + 32 * s, y + 57 * s), (x + 58 * s, y + 56 * s), (x, y)]
    els = [P(pts, color, 5)]
    for a in (-150, -110, -70):
        r1, r2 = 18 * s, 40 * s
        els.append(P([(x + r1 * math.cos(math.radians(a)), y + r1 * math.sin(math.radians(a))),
                       (x + r2 * math.cos(math.radians(a)), y + r2 * math.sin(math.radians(a)))], ORANGE, 5, amp=0.2, w=0.05))
    return els

def wave(x, y, w, amp=30, color=TEAL, periods=2.5):
    pts = [(x + w * i / 120, y + amp * math.sin(2 * math.pi * periods * i / 120)) for i in range(121)]
    p = P(pts, color, 6, amp=0.4)
    return [p] + head(p["pts"], color, 6, 20)

def puzzle(x, y, s=60, color=PURPLE):
    k = s * 0.16
    pts = [(x, y), (x + s / 2 - k, y)] + ellipse_pts(x + s / 2, y, k, k, 180, 180, 16) + [(x + s, y), (x + s, y + s / 2 - k)] + \
          ellipse_pts(x + s, y + s / 2, k, k, -90, 180, 16) + [(x + s, y + s), (x, y + s), (x, y)]
    return [P(pts, INK, 4), FILL(pts, color, 0.25)]

def coin(cx, cy, r=42, color=YELLOW):
    return [P(circle_pts(cx, cy, r), INK, 5), FILL(circle_pts(cx, cy, r), color, 0.45), T("€", cx, cy + r * 0.38, int(r * 1.1), INK, center=True)]

def shield(cx, cy, s=1.0, color=GREEN):
    pts = [(cx, cy - 55 * s)] + bez((cx, cy - 55 * s), (cx + 25 * s, cy - 40 * s), (cx + 45 * s, cy - 42 * s), (cx + 50 * s, cy - 40 * s))[1:] + \
          bez((cx + 50 * s, cy - 40 * s), (cx + 50 * s, cy + 10 * s), (cx + 30 * s, cy + 40 * s), (cx, cy + 58 * s))[1:] + \
          bez((cx, cy + 58 * s), (cx - 30 * s, cy + 40 * s), (cx - 50 * s, cy + 10 * s), (cx - 50 * s, cy - 40 * s))[1:] + \
          bez((cx - 50 * s, cy - 40 * s), (cx - 45 * s, cy - 42 * s), (cx - 25 * s, cy - 40 * s), (cx, cy - 55 * s))[1:]
    return [P(pts, INK, 5), FILL(pts, color, 0.25), check(cx - 22 * s, cy, 0.75 * s, GREEN)]

def bolt(cx, cy, s=1.0, color=YELLOW):
    pts = [(cx + 10 * s, cy - 60 * s), (cx - 30 * s, cy + 8 * s), (cx - 2 * s, cy + 8 * s), (cx - 14 * s, cy + 60 * s), (cx + 32 * s, cy - 10 * s), (cx + 4 * s, cy - 10 * s), (cx + 10 * s, cy - 60 * s)]
    return [P(pts, INK, 5), FILL(pts, color, 0.55)]

def clock(cx, cy, r=42, color=INK):
    return [P(circle_pts(cx, cy, r), color, 5), P([(cx, cy), (cx, cy - r * 0.65)], color, 5, w=0.1), P([(cx, cy), (cx + r * 0.5, cy + r * 0.1)], color, 5, w=0.1)]

def cracked(x, y, s=1.0, color=RED):
    return [P(rect_pts(x, y, 90 * s, 80 * s, 8), INK, 5), P([(x + 40 * s, y), (x + 52 * s, y + 26 * s), (x + 36 * s, y + 44 * s), (x + 50 * s, y + 80 * s)], color, 5, w=0.2)]

def magnifier(cx, cy, r=34, color=INK):
    return [P(circle_pts(cx, cy, r), color, 6), P([(cx + r * 0.7, cy + r * 0.7), (cx + r * 1.7, cy + r * 1.7)], color, 9, w=0.1)]

def clipboard(x, y, w=70, h=90, color=INK):
    return [P(rect_pts(x, y, w, h, 8), color, 5), P(rect_pts(x + w * 0.3, y - 8, w * 0.4, 18, 4), color, 4, w=0.1)] + \
           [P([(x + 12, y + 30 + i * 18), (x + w - 12, y + 30 + i * 18)], GRAY, 3, amp=0.2, w=0.05) for i in range(3)]

def briefcase(x, y, w=86, h=62, color=INK):
    return [P(rect_pts(x, y, w, h, 8), color, 5), P([(x + w * 0.35, y), (x + w * 0.35, y - 14), (x + w * 0.65, y - 14), (x + w * 0.65, y)], color, 4, w=0.1),
            P([(x, y + h * 0.4), (x + w, y + h * 0.4)], color, 3, w=0.05)]

def laptop(x, y, w=100, h=64, color=INK):
    return [P(rect_pts(x + 8, y, w - 16, h, 6), color, 5), P([(x - 6, y + h + 12), (x + 8, y + h), (x + w - 8, y + h), (x + w + 6, y + h + 12), (x - 6, y + h + 12)], color, 5, w=0.2)]

def pencil(x, y, L=110, color=ORANGE):
    a = math.radians(-35); c, s_ = math.cos(a), math.sin(a)
    def R(px, py):
        return (x + px * c - py * s_, y + px * s_ + py * c)
    body = [R(0, -9), R(L, -9), R(L, 9), R(0, 9), R(0, -9)]
    tip = [R(0, -9), R(-26, 0), R(0, 9)]
    return [P(body, INK, 4), FILL(body, color, 0.4), P(tip, INK, 4, w=0.1)]

def padlock(cx, cy, open_=False, color=GREEN):
    body = rect_pts(cx - 30, cy - 10, 60, 50, 8)
    sh = circle_pts(cx + (14 if open_ else 0), cy - 10 - (14 if open_ else 0), 20, 180, 180, 20)
    return [P(sh, INK, 5), P(body, INK, 5), FILL(body, color, 0.35)]

def jar(x, y, w=140, h=170, label="", color=ORANGE):
    body = rect_pts(x, y + 26, w, h - 26, 26)
    els = [P(rect_pts(x + 10, y, w - 20, 30, 6), INK, 5), FILL(rect_pts(x + 10, y, w - 20, 30, 6), color, 0.5), P(body, INK, 5), FILL(body, color, 0.12)]
    if label:
        els += [P(rect_pts(x + 18, y + 80, w - 36, 54, 6), INK, 3, w=0.1), T(label, x + w / 2, y + 118, 30, INK, center=True)]
    return els

def trophy(cx, cy, s=1.0, color=YELLOW):
    cupp = [(cx - 60 * s, cy - 70 * s)] + bez((cx - 60 * s, cy - 70 * s), (cx - 60 * s, cy + 10 * s), (cx - 20 * s, cy + 30 * s), (cx, cy + 30 * s))[1:] + \
           bez((cx, cy + 30 * s), (cx + 20 * s, cy + 30 * s), (cx + 60 * s, cy + 10 * s), (cx + 60 * s, cy - 70 * s))[1:] + [(cx - 60 * s, cy - 70 * s)]
    return [P(cupp, INK, 6), FILL(cupp, color, 0.5),
            P(circle_pts(cx - 62 * s, cy - 40 * s, 24 * s, 90, 180, 16), INK, 5, w=0.1), P(circle_pts(cx + 62 * s, cy - 40 * s, 24 * s, -90, 180, 16), INK, 5, w=0.1),
            P([(cx, cy + 30 * s), (cx, cy + 60 * s)], INK, 6, w=0.1), P(rect_pts(cx - 40 * s, cy + 60 * s, 80 * s, 26 * s, 6), INK, 5, w=0.2)]

def download(cx, cy, s=1.0, color=BLUE):
    return [P([(cx, cy - 60 * s), (cx, cy + 10 * s)], color, 7)] + head([(cx, cy - 60 * s)] * 5 + [(cx, cy + 12 * s)], color, 7, 26) + \
           [P([(cx - 50 * s, cy), (cx - 50 * s, cy + 40 * s), (cx + 50 * s, cy + 40 * s), (cx + 50 * s, cy)], INK, 6)]

def trash(cx, cy, s=1.0, color=INK):
    body = [(cx - 34 * s, cy - 30 * s), (cx - 26 * s, cy + 50 * s), (cx + 26 * s, cy + 50 * s), (cx + 34 * s, cy - 30 * s)]
    return [P([(cx - 44 * s, cy - 34 * s), (cx + 44 * s, cy - 34 * s)], color, 6), P([(cx - 12 * s, cy - 34 * s), (cx - 10 * s, cy - 46 * s), (cx + 10 * s, cy - 46 * s), (cx + 12 * s, cy - 34 * s)], color, 5, w=0.1),
            P(body, color, 5)] + [P([(cx + d * s, cy - 18 * s), (cx + d * 0.8 * s, cy + 38 * s)], GRAY, 4, w=0.05) for d in (-14, 0, 14)]

def bulb(cx, cy, s=1.0, color=YELLOW):
    glass = circle_pts(cx, cy, 40 * s, 140, 260, 50)
    return [P(glass, INK, 5), FILL(circle_pts(cx, cy, 40 * s), color, 0.4),
            P(rect_pts(cx - 18 * s, cy + 30 * s, 36 * s, 26 * s, 4), INK, 5, w=0.1)] + \
           [P([(cx + 58 * s * math.cos(math.radians(a)), cy + 58 * s * math.sin(math.radians(a))), (cx + 76 * s * math.cos(math.radians(a)), cy + 76 * s * math.sin(math.radians(a)))], ORANGE, 5, amp=0.2, w=0.05) for a in (-150, -90, -30)]

def scroll(x, y, w, h, color=YELLOW):
    return [P(rect_pts(x, y, w, h, 6), INK, 5), FILL(rect_pts(x, y, w, h, 6), color, 0.16),
            P(ellipse_pts(x + w / 2, y, w / 2 + 14, 18, 180, 180), INK, 5, w=0.2), P(ellipse_pts(x + w / 2, y + h, w / 2 + 14, 18, 0, 180), INK, 5, w=0.2)]

def sweat(cx, cy, color=BLUE):
    pts = [(cx, cy - 20)] + bez((cx, cy - 20), (cx + 14, cy), (cx + 10, cy + 14), (cx, cy + 14))[1:] + bez((cx, cy + 14), (cx - 10, cy + 14), (cx - 14, cy), (cx, cy - 20))[1:]
    return [P(pts, color, 4), FILL(pts, color, 0.35)]

def code_line(x, y, s, size=52, color=INK):
    return T(s, x, y, size, color, bold=False, font=MONO)

def mono_x(prefix, size):
    return tw(prefix, size, bold=False, font=MONO)
