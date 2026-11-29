# -*- coding: utf-8 -*-
"""Motor v2 de animación tipo pizarra.

Novedades respecto a la v1:
- Sincronía por palabra: en la lista de dibujos de un paso, "@palabra" hace que lo que sigue
  empiece a dibujarse justo cuando la voz dice esa palabra (edge-tts WordBoundary).
- Subtítulos cronometrados por palabra.
- Mano con rotulador más realista, con sombra, que se inclina según la posición y
  "escribe" con vaivén; en las pausas cortas descansa junto al dibujo en vez de irse.
- Los rellenos se colorean con la mano (barrido en zigzag) en vez de aparecer.
- Comprobación automática de solapes y de textos fuera de sitio (lint).
- Audio normalizado, fundido final a blanco y versión ligera para el móvil.
"""
import asyncio, bisect, hashlib, json, math, os, random, re, subprocess, unicodedata, wave
import cairo, edge_tts, imageio_ffmpeg

W, H, FPS, SR = 1920, 1080, 30, 48000
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
INK = (0.13, 0.13, 0.15)
BLUE, RED, GREEN = (0.20, 0.45, 0.80), (0.85, 0.22, 0.20), (0.18, 0.60, 0.35)
ORANGE, YELLOW, GRAY = (0.93, 0.50, 0.10), (1.0, 0.82, 0.20), (0.55, 0.55, 0.58)
PURPLE, TEAL, PINK = (0.50, 0.32, 0.75), (0.10, 0.55, 0.55), (0.85, 0.30, 0.55)
HAND_FONT = "Ink Free"
MONO = "Cascadia Mono"
SUB_TOP = 900          # por debajo van los subtítulos
BG = (0.985, 0.983, 0.975)
_rng = random.Random(7)

# ═════════════ geometría con temblor de mano ═════════════
def wobble(pts, amp=1.6):
    if len(pts) < 2 or amp <= 0:
        return list(pts)
    ph1, ph2 = _rng.uniform(0, 6.28), _rng.uniform(0, 6.28)
    out, acc = [], 0.0
    for i, (x, y) in enumerate(pts):
        if i:
            acc += math.dist(pts[i - 1], pts[i])
        j = pts[min(i + 1, len(pts) - 1)]; k = pts[max(i - 1, 0)]
        dx, dy = j[0] - k[0], j[1] - k[1]; n = math.hypot(dx, dy) or 1
        off = amp * (math.sin(acc / 37 + ph1) + 0.6 * math.sin(acc / 13 + ph2))
        out.append((x - dy / n * off, y + dx / n * off))
    return out

def densify(pts, step=6):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / step))
        for i in range(1, n + 1):
            out.append((a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n))
    return out

def bez(p0, p1, p2, p3, n=40):
    return [((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0],
             (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1])
            for t in [i / n for i in range(n + 1)]]

def plen(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))

# ═════════════ elementos ═════════════
def P(pts, color=INK, width=6, amp=1.6, w=1.0):
    """Trazo. w<1 lo hace más rápido (detalles)."""
    return dict(kind="path", pts=wobble(densify(pts), amp), color=color, width=width, w=w)

def T(s, x, y, size=56, color=INK, bold=True, center=False, font=HAND_FONT, w=1.0, align=None):
    return dict(kind="text", s=s, x=x, y=y, size=size, color=color, bold=bold,
                align=align or ("center" if center else "left"), font=font, w=w)

def FILL(pts, color, alpha=0.16):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return dict(kind="fill", pts=list(pts), color=color, alpha=alpha,
                bbox=(min(xs), min(ys), max(xs), max(ys)))

def rect_pts(x, y, w, h, r=14):
    r = max(1, min(r, w / 2, h / 2))
    pts = []
    for cx, cy, a0 in [(x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)]:
        for k in range(0, 91, 10):
            a = math.radians(a0 + k); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts + [pts[0]]

def circle_pts(cx, cy, r, a0=-90, sweep=360, n=72):
    return [(cx + r * math.cos(math.radians(a0 + sweep * i / n)), cy + r * math.sin(math.radians(a0 + sweep * i / n))) for i in range(n + 1)]

def ellipse_pts(cx, cy, rx, ry, a0=0, sweep=360, n=60):
    return [(cx + rx * math.cos(math.radians(a0 + sweep * i / n)), cy + ry * math.sin(math.radians(a0 + sweep * i / n))) for i in range(n + 1)]

def head(pts, color=INK, width=6, size=26):
    (x1, y1), (x2, y2) = pts[max(0, len(pts) - 6)], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    return [P([(x2 - size * math.cos(a - 0.5), y2 - size * math.sin(a - 0.5)), (x2, y2),
               (x2 - size * math.cos(a + 0.5), y2 - size * math.sin(a + 0.5))], color, width, amp=0.6, w=0.3)]

def arrow(p1, p2, bend=0.0, color=INK, width=6, hs=26):
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    c = (mx - dy * bend, my + dx * bend)
    pts = bez(p1, ((p1[0] + c[0]) / 2, (p1[1] + c[1]) / 2), ((p2[0] + c[0]) / 2, (p2[1] + c[1]) / 2), p2)
    path = P(pts, color, width)
    return [path] + head(path["pts"], color, width, hs)

# ═════════════ texto ═════════════
_meas = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))

def set_font(cr, el):
    cr.select_font_face(el["font"], cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if el["bold"] else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(el["size"])

def text_box(el):
    """(x izquierda, avance)"""
    set_font(_meas, el)
    adv = _meas.text_extents(el["s"]).x_advance
    if el["align"] == "center":
        return el["x"] - adv / 2, adv
    if el["align"] == "right":
        return el["x"] - adv, adv
    return el["x"], adv

def text_ink(el):
    """Caja real de la tinta del texto: (x0, y0, x1, y1)."""
    x, _ = text_box(el)
    set_font(_meas, el)
    e = _meas.text_extents(el["s"])
    return (x + e.x_bearing, el["y"] + e.y_bearing, x + e.x_bearing + e.width, el["y"] + e.y_bearing + e.height)

def tw(s, size, bold=True, font=HAND_FONT):
    return text_box(dict(s=s, x=0, y=0, size=size, bold=bold, align="left", font=font))[1]

# ═════════════ ritmo de dibujo ═════════════
def weight(el):
    if el["kind"] == "path":
        return max(0.10, plen(el["pts"]) / 1100) * (el["w"] if el["w"] < 1 else 1.0)
    if el["kind"] == "text":
        return (0.15 + len(el["s"]) * 0.045) * el.get("w", 1.0)
    if el["kind"] == "fill":
        x0, y0, x1, y1 = el["bbox"]
        return 0.18 + math.sqrt(max(1.0, (x1 - x0) * (y1 - y0))) / 1000
    return 0.2

def schedule(els, t0, t1):
    ws = [weight(e) for e in els]
    tot = sum(ws) or 1
    span = max(0.25, t1 - t0)
    k = span / tot if tot > span else 1.0
    t = t0
    for e, w in zip(els, ws):
        e["t0"], e["dur"] = t, max(0.06, w * k)
        t += e["dur"]
    return t

# ═════════════ dibujo de elementos ═════════════
def partial_pts(pts, f):
    if f >= 1:
        return pts, pts[-1]
    L = plen(pts) * f; acc = 0.0; out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b)
        if acc + d >= L:
            r = (L - acc) / d if d else 0
            p = (a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r)
            out.append(p); return out, p
        out.append(b); acc += d
    return out, pts[-1]

def draw_el(cr, el, f, t):
    """Dibuja con progreso f (0..1). Devuelve la punta del rotulador o None."""
    k = el["kind"]
    if k == "fill":
        x0, y0, x1, y1 = el["bbox"]
        cr.save()
        if f < 1:
            cr.rectangle(x0 - 4, y0 - 4, (x1 - x0 + 8) * f, y1 - y0 + 8); cr.clip()
        cr.set_source_rgba(*el["color"], el["alpha"])
        cr.move_to(*el["pts"][0])
        for p in el["pts"][1:]:
            cr.line_to(*p)
        cr.close_path(); cr.fill(); cr.restore()
        if f >= 1:
            return None
        x = x0 + (x1 - x0) * f
        y = y0 + (y1 - y0) * (0.5 + 0.40 * math.sin(f * max(1.0, x1 - x0) / 15.0))
        return (x, y)
    if k == "path":
        pts, tip = partial_pts(el["pts"], f)
        cr.set_source_rgb(*el["color"]); cr.set_line_width(el["width"])
        cr.move_to(*pts[0])
        for p in pts[1:]:
            cr.line_to(*p)
        cr.stroke()
        return tip
    if k == "text":
        x, wdt = text_box(el)
        cr.save()
        if f < 1:
            cr.rectangle(x - 30, el["y"] - el["size"] * 1.5, wdt * f + 30, el["size"] * 2.4); cr.clip()
        set_font(cr, el); cr.set_source_rgb(*el["color"]); cr.move_to(x, el["y"]); cr.show_text(el["s"])
        cr.restore()
        s = el["size"]
        return (x + wdt * f + math.cos(t * 41) * s * 0.05, el["y"] - s * 0.3 + math.sin(t * 44) * s * 0.17)
    return None

# ═════════════ mano con rotulador ═════════════
SKIN_L, SKIN_D = (0.99, 0.85, 0.72), (0.90, 0.67, 0.52)
OUTLINE = (0.40, 0.25, 0.17)

def _p_palm(cr):
    cr.move_to(150, -66)
    cr.curve_to(215, -96, 300, -88, 330, -30)
    cr.curve_to(352, 20, 332, 96, 280, 118)
    cr.curve_to(228, 140, 170, 120, 146, 72)
    cr.curve_to(128, 30, 126, -40, 150, -66)
    cr.close_path()

def _p_sleeve(cr):
    cr.move_to(292, -96); cr.line_to(760, -150); cr.line_to(790, 210); cr.line_to(312, 150)
    cr.curve_to(285, 100, 278, -40, 292, -96); cr.close_path()

def _p_cuff(cr):
    cr.move_to(292, -96); cr.line_to(352, -103)
    cr.curve_to(338, -40, 345, 90, 372, 157); cr.line_to(312, 150)
    cr.curve_to(285, 100, 278, -40, 292, -96); cr.close_path()

def _p_curled(cr, cx, cy, rx, ry, rot):
    cr.save(); cr.translate(cx, cy); cr.rotate(rot); cr.scale(rx, ry)
    cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()

def _p_thumb(cr, close=True):
    cr.move_to(214, 30)
    cr.curve_to(170, 20, 122, 10, 88, 9)
    cr.curve_to(64, 9, 62, 35, 84, 38)
    cr.curve_to(126, 46, 172, 62, 218, 72)
    if close:
        cr.close_path()

def _p_index(cr, close=True):
    cr.move_to(212, -68)
    cr.curve_to(160, -62, 112, -46, 74, -27)
    cr.curve_to(52, -16, 56, 5, 78, 0)
    cr.curve_to(118, -9, 162, -16, 212, -18)
    if close:
        cr.close_path()

def _p_marker(cr):
    cr.move_to(0, 0); cr.line_to(26, -9); cr.line_to(42, -14); cr.line_to(238, -14)
    cr.line_to(238, 14); cr.line_to(42, 14); cr.line_to(26, 9); cr.close_path()

def _silhouette(cr):
    _p_sleeve(cr); _p_palm(cr)
    for c in ((150, 56, 40, 22, 0.25), (184, 84, 38, 21, 0.25), (214, 106, 33, 19, 0.25)):
        _p_curled(cr, *c)
    _p_marker(cr); _p_thumb(cr); _p_index(cr)

def _skin_grad():
    g = cairo.LinearGradient(0, -90, 40, 130)
    g.add_color_stop_rgb(0, *SKIN_L); g.add_color_stop_rgb(1, *SKIN_D)
    return g

def _fill_stroke(cr, path_fn, src, lw=3.2, stroke=OUTLINE, open_fn=None):
    path_fn(cr)
    if isinstance(src, tuple):
        cr.set_source_rgb(*src)
    else:
        cr.set_source(src)
    if open_fn is None:
        cr.fill_preserve(); cr.set_source_rgb(*stroke); cr.set_line_width(lw); cr.stroke()
    else:
        cr.fill(); open_fn(cr); cr.set_source_rgb(*stroke); cr.set_line_width(lw); cr.stroke()

HAND_SCALE = 0.86

def draw_hand(cr, x, y, ang=0.60):
    cr.save()
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    # sombra suave sobre la pizarra
    for off, a in ((26, 0.045), (17, 0.06), (9, 0.07)):
        cr.save(); cr.translate(x + off, y + off * 1.15); cr.rotate(ang); cr.scale(HAND_SCALE, HAND_SCALE)
        cr.new_path(); _silhouette(cr)
        cr.set_source_rgba(0, 0, 0, a); cr.set_fill_rule(cairo.FILL_RULE_WINDING); cr.fill()
        cr.restore()
    cr.translate(x, y); cr.rotate(ang); cr.scale(HAND_SCALE, HAND_SCALE)
    # manga y puño
    sg = cairo.LinearGradient(0, -150, 0, 210)
    sg.add_color_stop_rgb(0, 0.32, 0.47, 0.70); sg.add_color_stop_rgb(1, 0.20, 0.31, 0.50)
    _fill_stroke(cr, _p_sleeve, sg, 3.5, (0.12, 0.18, 0.30))
    _fill_stroke(cr, _p_cuff, (0.40, 0.56, 0.78), 3.0, (0.12, 0.18, 0.30))
    cr.set_source_rgb(0.95, 0.95, 0.95); cr.arc(338, 104, 6, 0, 2 * math.pi); cr.fill()
    # palma y dedos recogidos
    _fill_stroke(cr, _p_palm, _skin_grad())
    for c in ((214, 106, 33, 19, 0.25), (184, 84, 38, 21, 0.25), (150, 56, 40, 22, 0.25)):
        _fill_stroke(cr, lambda cr, c=c: _p_curled(cr, *c), _skin_grad(), 3.0)
    # nudillos
    cr.set_source_rgba(*OUTLINE, 0.55); cr.set_line_width(2.4)
    for (a, b, c2, d) in ((236, -70, 246, -52), (262, -64, 272, -44), (286, -52, 294, -32)):
        cr.move_to(a, b); cr.curve_to(a + 6, b + 4, c2 - 2, d - 4, c2, d); cr.stroke()
    # rotulador
    mg = cairo.LinearGradient(0, -14, 0, 14)
    mg.add_color_stop_rgb(0, 0.99, 0.99, 0.99); mg.add_color_stop_rgb(0.45, 0.93, 0.93, 0.94); mg.add_color_stop_rgb(1, 0.72, 0.73, 0.76)
    _fill_stroke(cr, _p_marker, mg, 3.0, (0.18, 0.18, 0.2))
    cr.set_source_rgb(0.08, 0.08, 0.09)
    cr.move_to(0, 0); cr.line_to(26, -9); cr.line_to(26, 9); cr.close_path(); cr.fill()
    cr.rectangle(26, -11, 16, 22); cr.fill()
    cr.set_source_rgb(0.15, 0.30, 0.60); cr.rectangle(120, -14, 46, 28); cr.fill()
    cr.set_source_rgb(0.10, 0.10, 0.12); cr.rectangle(226, -16, 18, 32); cr.fill()
    # pulgar
    _fill_stroke(cr, _p_thumb, _skin_grad(), open_fn=lambda cr: _p_thumb(cr, False))
    cr.set_source_rgba(1, 0.92, 0.88, 0.9); cr.save(); cr.translate(90, 22); cr.rotate(0.12); cr.scale(12, 7)
    cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    # índice
    _fill_stroke(cr, _p_index, _skin_grad(), open_fn=lambda cr: _p_index(cr, False))
    cr.set_source_rgba(1, 0.92, 0.88, 0.9); cr.save(); cr.translate(76, -14); cr.rotate(-0.3); cr.scale(12, 7)
    cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    cr.set_source_rgba(*OUTLINE, 0.6); cr.set_line_width(2.2)
    for xx in (128, 162):
        cr.move_to(xx, -46 + (xx - 128) * -0.1); cr.curve_to(xx + 3, -36, xx + 3, -26, xx, -18); cr.stroke()
    cr.restore()

# ═════════════ narración: palabras, anclas y subtítulos ═════════════
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9#+]", "", s)

def spoken_tokens(text):
    return [n for n in (norm(w) for w in text.split()) if n]

def disp_of(tpl):
    return re.sub(r"\{([^|}]*)\|([^}]*)\}", r"\1", tpl)

def say_of(tpl):
    return re.sub(r"\{([^|}]*)\|([^}]*)\}", r"\2", tpl)

def align(tokens, words, dur):
    """Tiempo (inicio, fin) de cada token hablado, usando las marcas de edge-tts."""
    wn = [(s, d, norm(tx)) for s, d, tx in words]
    wn = [x for x in wn if x[2]]
    times = [None] * len(tokens)
    j = 0
    for i, tk in enumerate(tokens):
        for k in range(j, min(j + 6, len(wn))):
            w = wn[k][2]
            if w == tk or (len(tk) >= 3 and (w.startswith(tk[:3]) or tk.startswith(w[:3]))):
                times[i] = (wn[k][0], wn[k][0] + wn[k][1]); j = k + 1; break
    # huecos: interpolación lineal
    known = [i for i, v in enumerate(times) if v]
    if not known:
        n = max(1, len(tokens))
        return [(dur * i / n, dur * (i + 1) / n) for i in range(len(tokens))]
    for i in range(len(tokens)):
        if times[i] is None:
            prev = max([k for k in known if k < i], default=None)
            nxt = min([k for k in known if k > i], default=None)
            a = times[prev][1] if prev is not None else 0.0
            b = times[nxt][0] if nxt is not None else dur
            lo = prev if prev is not None else -1
            hi = nxt if nxt is not None else len(tokens)
            fr = (i - lo) / (hi - lo)
            st = a + (b - a) * fr
            times[i] = (st, st + 0.2)
    return times

def find_anchor(tokens, anc, start):
    a = norm(anc)
    for i in range(start, len(tokens)):
        tk = tokens[i]
        if tk == a or (len(a) >= 4 and tk.startswith(a)):
            return i
    return None

def cue_templates(tpl, maxlen=88):
    atoms = re.findall(r"\{[^}]*\}|.", tpl, flags=re.S)
    pieces, cur = [], []
    for i, a in enumerate(atoms):
        cur.append(a)
        if a in ".!?;:," and (i + 1 == len(atoms) or atoms[i + 1] == " "):
            pieces.append("".join(cur).strip()); cur = []
    if "".join(cur).strip():
        pieces.append("".join(cur).strip())
    out, buf = [], ""
    for p in pieces:
        if buf and len(disp_of(buf)) + 1 + len(disp_of(p)) > maxlen:
            out.append(buf); buf = p
        else:
            buf = (buf + " " + p).strip()
        if disp_of(p).endswith((".", "!", "?")):
            out.append(buf); buf = ""
    if buf:
        out.append(buf)
    return out

# ═════════════ render de un fotograma ═════════════
def wrap(cr, s, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and cr.text_extents(t).x_advance > maxw:
            lines.append(cur); cur = w
        else:
            cur = t
    return lines + [cur]

def draw_subtitle(cr, s):
    cr.select_font_face("Segoe UI", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(36)
    lines = wrap(cr, s, 1500)
    bh = 52 * len(lines) + 24; y0 = H - 38 - bh
    wmax = max(cr.text_extents(l).x_advance for l in lines)
    x0 = (W - wmax) / 2 - 28; r = 16; x1 = x0 + wmax + 56
    cr.set_source_rgba(0.1, 0.1, 0.12, 0.80)
    cr.new_sub_path(); cr.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); cr.arc(x1 - r, y0 + bh - r, r, 0, math.pi / 2)
    cr.arc(x0 + r, y0 + bh - r, r, math.pi / 2, math.pi); cr.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); cr.close_path(); cr.fill()
    cr.set_source_rgb(1, 1, 1)
    for i, l in enumerate(lines):
        cr.move_to((W - cr.text_extents(l).x_advance) / 2, y0 + 48 + i * 52); cr.show_text(l)

class Hand:
    def __init__(self):
        self.x, self.y = W + 500.0, H + 450.0
        self.last = None

def render_frame(cr, t, scenes, cam_x, panning, hand, cues, starts, show_hand=True, show_subs=True, cue_starts=None):
    cr.set_source_rgb(*BG); cr.paint()
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    tip = None
    for si, sc in enumerate(scenes):
        ox = si * W - cam_x
        if ox <= -W or ox >= W:
            continue
        cr.save(); cr.translate(ox, 0)
        for fill_pass in (True, False):
            for el in sc:
                if (el["kind"] == "fill") != fill_pass or t < el["t0"]:
                    continue
                f = min(1.0, (t - el["t0"]) / el["dur"])
                p = draw_el(cr, el, f, t)
                if p is not None and f < 1:
                    tip = (p[0] + ox, p[1])
        cr.restore()
    if show_hand and hand is not None:
        if tip is not None:
            target, k = tip, 0.55
            hand.last = tip
        else:
            i = bisect.bisect_right(starts, t)
            soon = i < len(starts) and starts[i] - t < 1.1
            near = hand.last is not None and math.dist((hand.x, hand.y), hand.last) < 260
            if soon and near and not panning:
                target, k = (hand.last[0] + 46, hand.last[1] + 64), 0.18
            else:
                target, k = (W + 520, H + 460), 0.10
        hand.x += (target[0] - hand.x) * k; hand.y += (target[1] - hand.y) * k
        if hand.x < W + 360 and hand.y < H + 330:
            ang = 0.56 + max(-0.18, min(0.18, (hand.x - 1150) / 1920 * 0.30)) - max(0.0, (hand.y - 700) / 1080 * 0.25)
            draw_hand(cr, hand.x, hand.y, ang)
    if show_subs:
        i = bisect.bisect_right(cue_starts if cue_starts is not None else [c[0] for c in cues], t) - 1
        if 0 <= i < len(cues) and cues[i][0] <= t < cues[i][1]:
            draw_subtitle(cr, cues[i][2])

# ═════════════ comprobación de maquetación ═════════════
def _inter(a, b, m=0):
    return a[0] + m < b[2] and b[0] + m < a[2] and a[1] + m < b[3] and b[1] + m < a[3]

def lint_scene(els):
    issues = []
    texts = [e for e in els if e["kind"] == "text" and not e.get("static")]
    statics = [e for e in els if e["kind"] == "text" and e.get("static")]
    boxes = [(text_ink(e), e) for e in texts]
    for st in statics:
        sb = text_ink(st)
        for b, e in boxes:
            if _inter(sb, b, 0):
                issues.append(f"choca con la etiqueta del capítulo: '{e['s']}'")
    for b, e in boxes:
        if b[0] < 40 or b[2] > W - 40 or b[1] < 40:
            issues.append(f"texto fuera del lienzo: '{e['s']}'")
        if b[3] > SUB_TOP:
            issues.append(f"texto en la franja de subtítulos: '{e['s']}' (y={b[3]:.0f})")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if _inter(boxes[i][0], boxes[j][0], 2):
                issues.append(f"textos solapados: '{boxes[i][1]['s']}' / '{boxes[j][1]['s']}'")
    paths = [e for e in els if e["kind"] == "path"]
    for b, e in boxes:
        sb = (b[0] + 3, b[1] + 3, b[2] - 3, b[3] - 3)
        hits = 0
        for p in paths:
            for (x, y) in p["pts"][::2]:
                if sb[0] < x < sb[2] and sb[1] < y < sb[3]:
                    hits += 1
        if hits > 2:
            issues.append(f"una línea cruza el texto '{e['s']}' ({hits} puntos)")
    for p in paths:
        ys = [q[1] for q in p["pts"]]; xs = [q[0] for q in p["pts"]]
        if max(ys) > SUB_TOP + 8:
            issues.append(f"dibujo en la franja de subtítulos (y={max(ys):.0f})")
        if min(xs) < 20 or max(xs) > W - 20 or min(ys) < 20:
            issues.append("dibujo fuera del lienzo")
    return issues

# ═════════════ TTS ═════════════
async def _tts_words(text, mp3, js, voice, rate):
    if os.path.exists(mp3) and os.path.exists(js) and os.path.getsize(mp3) > 1000:
        return
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    audio, words = bytearray(), []
    async for ch in comm.stream():
        if ch["type"] == "audio":
            audio.extend(ch["data"])
        elif ch["type"] == "WordBoundary":
            words.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
    with open(mp3, "wb") as f:
        f.write(audio)
    with open(js, "w", encoding="utf8") as f:
        json.dump(words, f, ensure_ascii=False)

def _run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-3000:])

# ═════════════ montaje ═════════════
def build(story, out_path=None, work="work", voice="es-ES-AlvaroNeural", rate="+10%", pan=0.75, lead=0.22, gap=0.28,
          scene_hold=0.25, tail=2.6, preview_dir=None, only=None, mobile_path=None, scene_range=None, log=print):
    """story: [{chapter, static:[...], chunks:[{tpl, draw}]}]. Devuelve dict con duración, capítulos y avisos."""
    os.makedirs(work, exist_ok=True)
    if scene_range:
        story = story[scene_range[0]:scene_range[1]]
    chunks = [c for sc in story for c in sc["chunks"]]
    for c in chunks:
        c["say"] = say_of(c["tpl"]); c["sub"] = disp_of(c["tpl"])
        key = hashlib.md5((voice + rate + c["say"]).encode()).hexdigest()[:14]
        c["mp3"] = os.path.join(work, f"v_{key}.mp3"); c["js"] = os.path.join(work, f"v_{key}.json")

    async def all_tts():
        sem = asyncio.Semaphore(6)
        async def one(c):
            async with sem:
                for k in range(5):
                    try:
                        await _tts_words(c["say"], c["mp3"], c["js"], voice, rate); return
                    except Exception as e:
                        log(f"reintento TTS: {e}"); await asyncio.sleep(2 + k)
                raise RuntimeError("TTS falló")
        await asyncio.gather(*(one(c) for c in chunks))
    asyncio.run(all_tts())

    pcm_parts, t = [], 0.0
    scenes, cues, pans, chapters, ends, warnings = [], [], [], [], [], []
    sil = lambda s: b"\0\0" * int(round(s * SR))
    for si, sc in enumerate(story):
        if si:
            pans.append((t, t + pan, si)); pcm_parts.append(sil(pan)); t += pan
        if sc.get("chapter"):
            chapters.append((t, sc["chapter"]))
        els_scene = []
        for el in sc.get("static", []):
            el["t0"], el["dur"], el["static"] = -1e9, 1e-6, True
            els_scene.append(el)
        for c in sc["chunks"]:
            wav = c["mp3"][:-4] + ".wav"
            if not os.path.exists(wav):
                _run([FFMPEG, "-y", "-loglevel", "error", "-i", c["mp3"], "-ac", "1", "-ar", str(SR), wav])
            wf = wave.open(wav, "rb"); pcm = wf.readframes(wf.getnframes()); dur = wf.getnframes() / SR; wf.close()
            with open(c["js"], encoding="utf8") as f:
                words = json.load(f)
            s0 = t + lead
            tokens = spoken_tokens(c["say"])
            times = align(tokens, words, dur)
            # grupos por anclas
            groups = [[None, []]]
            for e in c["draw"]:
                if isinstance(e, str) and e.startswith("@"):
                    groups.append([e[1:], []])
                elif isinstance(e, dict):
                    groups[-1][1].append(e)
            starts_g, last_i = [], 0
            for anc, _ in groups:
                if anc is None:
                    starts_g.append(s0 + 0.05)
                    continue
                i = find_anchor(tokens, anc, last_i)
                if i is None:
                    warnings.append(f"escena {si}: no encuentro la palabra '@{anc}' en: {c['sub'][:60]}…")
                    starts_g.append(None)
                else:
                    starts_g.append(s0 + max(0.0, times[i][0] - 0.12)); last_i = i + 1
            end_all = s0 + max(0.6, min(dur * 0.93, (times[-1][1] if times else dur) + 0.2))
            prev_end = s0 + 0.05
            for gi, (anc, els) in enumerate(groups):
                st = starts_g[gi] if starts_g[gi] is not None else prev_end
                st = max(st, prev_end)
                nxt = next((x for x in starts_g[gi + 1:] if x is not None), None)
                limit = (nxt - 0.06) if nxt is not None else end_all
                if els:
                    prev_end = schedule(els, st, max(st + 0.25, limit))
                els_scene += els
            # subtítulos cronometrados por palabra
            k = 0
            for ct in cue_templates(c["tpl"]):
                n = len(spoken_tokens(say_of(ct)))
                if n == 0:
                    continue
                a = times[min(k, len(times) - 1)][0]; b = times[min(k + n - 1, len(times) - 1)][1]
                cues.append([s0 + a, s0 + b, disp_of(ct)])
                k += n
            pcm_parts.append(sil(lead) + pcm + sil(gap))
            t += lead + dur + gap
        pcm_parts.append(sil(scene_hold)); t += scene_hold
        scenes.append(els_scene); ends.append(t)
    # pulir subtítulos: sin huecos cortos, sin solapes
    cues.sort(key=lambda c: c[0])
    for i in range(len(cues)):
        end = cues[i][1] + 0.35
        if i + 1 < len(cues):
            nxt = cues[i + 1][0]
            end = min(end, nxt - 0.02)
            if nxt - end < 0.45:
                end = nxt - 0.02
        cues[i][1] = max(end, cues[i][0] + 0.3)
    cue_starts = [c[0] for c in cues]
    starts = sorted(e["t0"] for sc in scenes for e in sc if not e.get("static"))
    info = dict(duration=t, chapters=chapters, warnings=warnings)

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    if preview_dir:
        os.makedirs(preview_dir, exist_ok=True)
        lint = {}
        for si in range(len(scenes)):
            iss = lint_scene(scenes[si])
            if iss:
                lint[si] = iss
            if only and si not in only:
                continue
            render_frame(cr, ends[si] - 0.01, scenes, si * W, False, None, [], [], show_hand=False, show_subs=False)
            surf.write_to_png(os.path.join(preview_dir, f"e{si:02d}.png"))
        info["lint"] = lint
        return info

    pcm_parts.append(sil(tail)); t += tail
    info["duration"] = t
    wav_all = os.path.join(work, "audio.wav")
    wf = wave.open(wav_all, "wb"); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    for p in pcm_parts:
        wf.writeframes(p)
    wf.close()
    meta = os.path.join(work, "chapters.txt")
    with open(meta, "w", encoding="utf8") as f:
        f.write(";FFMETADATA1\n")
        for i, (a, name) in enumerate(chapters):
            b = chapters[i + 1][0] if i + 1 < len(chapters) else t
            f.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(a * 1000)}\nEND={int(b * 1000)}\ntitle={name}\n")
    nframes = int(t * FPS)
    vf = f"fade=t=in:st=0:d=0.4:color=white,fade=t=out:st={t - 1.2:.2f}:d=1.2:color=white,format=yuv420p"
    af = f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample={SR},afade=t=out:st={t - 1.2:.2f}:d=1.2"
    proc = subprocess.Popen([FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-i", wav_all, "-i", meta, "-map", "0:v", "-map", "1:a",
                             "-map_metadata", "2", "-map_chapters", "2", "-vf", vf, "-af", af,
                             "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-tune", "animation", "-pix_fmt", "yuv420p", "-profile:v", "high",
                             "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{t:.3f}", out_path],
                            stdin=subprocess.PIPE)
    hand = Hand()
    for fi in range(nframes):
        tt = fi / FPS
        cam, panning = 0.0, False
        for (a, b, si) in pans:
            if tt >= b:
                cam = si * W
            elif tt >= a:
                u = (tt - a) / (b - a); u = u * u * (3 - 2 * u)
                cam = (si - 1 + u) * W; panning = True
        render_frame(cr, tt, scenes, cam, panning, hand, cues, starts, cue_starts=cue_starts)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
        if fi % 3000 == 0:
            log(f"fotograma {fi}/{nframes}")
    proc.stdin.close(); proc.wait()
    if proc.returncode:
        raise RuntimeError("ffmpeg falló")
    if mobile_path:
        for crf in (30, 33, 36):
            _run([FFMPEG, "-y", "-loglevel", "error", "-i", out_path, "-map", "0:v", "-map", "0:a", "-map_chapters", "0", "-map_metadata", "0",
                  "-vf", "scale=1280:720,format=yuv420p", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high",
                  "-preset", "slow", "-crf", str(crf), "-tune", "animation", "-c:a", "aac", "-b:a", "96k",
                  "-movflags", "+faststart", mobile_path])
            if os.path.getsize(mobile_path) < 29 * 1024 * 1024:
                break
    return info
