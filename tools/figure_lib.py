"""Anatomical mannequin helpers for the posture diagrams (v2 - silhouette style).

Scale: crown y=28, sole y=418  -> 390px ~= 175cm, so 1px ~= 0.45cm.
Panel 360 x 460.
"""
import math

INK = "#0F172A"
DARK = "#243144"      # near-side body
DARKER = "#1A2434"
MID = "#41546E"       # seams / far-side body detail
FAR = "#8494A9"       # far-side limbs (behind body) - lighter, outlined white
ORANGE = "#F97316"
ORANGE_D = "#C2410C"
BLUE = "#2563EB"
STEEL = "#9AA8BA"
BAR = "#B8C4D4"
IRON = "#3E4C63"
WHITE = "#FFFFFF"
MUTED = "#64748B"

W, H = 360, 500
GROUND = 418


# ------------------------------------------------------------------ geometry
def _u(dx, dy):
    L = math.hypot(dx, dy) or 1.0
    return dx / L, dy / L


def smooth(pts, closed=False, tension=1.0):
    n = len(pts)
    if n < 3:
        d = "M %.2f %.2f" % pts[0]
        for p in pts[1:]:
            d += " L %.2f %.2f" % p
        return d
    P = list(pts)
    if closed:
        P = [pts[-1]] + list(pts) + [pts[0], pts[1]]
    else:
        P = [pts[0]] + list(pts) + [pts[-1]]
    d = "M %.2f %.2f" % (P[1][0], P[1][1])
    for i in range(1, n + (1 if closed else 0)):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6.0 * tension,
              p1[1] + (p2[1] - p0[1]) / 6.0 * tension)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6.0 * tension,
              p2[1] - (p3[1] - p1[1]) / 6.0 * tension)
        d += " C %.2f %.2f %.2f %.2f %.2f %.2f" % (c1[0], c1[1], c2[0], c2[1],
                                                   p2[0], p2[1])
    if closed:
        d += " Z"
    return d


def capsule(a, b, w, fill, w2=None, halo=0.0, opacity=1.0, stroke=None):
    """Tapered limb, a = wide end (proximal), b = narrow end."""
    w2 = w if w2 is None else w2
    ux, uy = _u(b[0] - a[0], b[1] - a[1])
    px, py = -uy, ux
    d = ("M %.2f %.2f Q %.2f %.2f %.2f %.2f L %.2f %.2f Q %.2f %.2f %.2f %.2f Z"
         % (a[0] + px * w / 2, a[1] + py * w / 2,
            a[0] + px * w / 2 + ux * w * 0.5, a[1] + py * w / 2 + uy * w * 0.5,
            b[0] + px * w2 / 2 + ux * w2 * 0.55, b[1] + py * w2 / 2 + uy * w2 * 0.55,
            b[0] - px * w2 / 2 + ux * w2 * 0.55, b[1] - py * w2 / 2 + uy * w2 * 0.55,
            a[0] - px * w / 2 + ux * w * 0.5, a[1] - py * w / 2 + uy * w * 0.5,
            a[0] - px * w / 2, a[1] - py * w / 2))
    out = []
    if halo:
        out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" '
                   'stroke-linejoin="round"/>' % (d, WHITE, halo))
    out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="1.1" '
               'stroke-linejoin="round" opacity="%.2f"/>'
               % (d, fill, stroke or fill, opacity))
    return "".join(out)


def body(pts, fill, halo=0.0, opacity=1.0, stroke=None):
    d = smooth(pts, closed=True)
    out = []
    if halo:
        out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" '
                   'stroke-linejoin="round"/>' % (d, WHITE, halo))
    out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="1.1" '
               'stroke-linejoin="round" opacity="%.2f"/>'
               % (d, fill, stroke or fill, opacity))
    return "".join(out)


def blob(c, rx, ry, rot, fill, halo=0.0, opacity=1.0):
    out = []
    tr = "rotate(%.1f %.1f %.1f)" % (rot, c[0], c[1])
    if halo:
        out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" '
                   'transform="%s" fill="none" stroke="%s" stroke-width="%.1f"/>'
                   % (c[0], c[1], rx, ry, tr, WHITE, halo))
    out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" transform="%s" '
               'fill="%s" opacity="%.2f"/>' % (c[0], c[1], rx, ry, tr, fill, opacity))
    return "".join(out)


def head(c, tilt=0.0, fill=DARK, r=18.5, face=-1, halo=0.0):
    """Head. face=-1 looks left, +1 right, 0 = symmetric front view."""
    g = ['<g transform="rotate(%.1f %.1f %.1f)">' % (tilt, c[0], c[1])]
    if face == 0:
        pts = [(c[0], c[1] - r), (c[0] + r * 0.80, c[1] - r * 0.44),
               (c[0] + r * 0.95, c[1] + r * 0.16), (c[0] + r * 0.62, c[1] + r * 0.78),
               (c[0] + r * 0.22, c[1] + r * 0.99), (c[0] - r * 0.22, c[1] + r * 0.99),
               (c[0] - r * 0.62, c[1] + r * 0.78), (c[0] - r * 0.95, c[1] + r * 0.16),
               (c[0] - r * 0.80, c[1] - r * 0.44)]
    else:
        pts = [(c[0], c[1] - r),
               (c[0] - face * r * 0.70, c[1] - r * 0.66),
               (c[0] - face * r * 0.97, c[1] + r * 0.02),
               (c[0] - face * r * 0.80, c[1] + r * 0.62),
               (c[0] - face * r * 0.34, c[1] + r * 0.98),
               (c[0] + face * r * 0.26, c[1] + r * 0.92),
               (c[0] + face * r * 0.68, c[1] + r * 0.56),
               (c[0] + face * r * 0.92, c[1] - r * 0.06),
               (c[0] + face * r * 0.66, c[1] - r * 0.72)]
    g.append(body(pts, fill, halo=halo))
    g.append("</g>")
    return "".join(g)


def hand(p, ang=0.0, r=7.0, fill=DARK, halo=0.0):
    return ('<g transform="translate(%.1f %.1f) rotate(%.1f)">'
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" '
            'fill="%s" stroke="%s" stroke-width="%.1f"/></g>'
            % (p[0], p[1], ang, -r, -r * 0.92, r * 2, r * 1.84, r * 0.85,
               fill, WHITE, halo if halo else 0))


def dumbbell(c, ang=0.0, plates=3, plate_h=23.0, plate_w=6.4, gap=1.3,
             bar_half=13.0, bar_h=4.6, light=False, ghost=False, opacity=1.0,
             half=None):
    """Loadable dumbbell: steel bar with stacked 5 lb plates each side."""
    plate_fill = WHITE if light else IRON
    plate_edge = "#94A3B8" if light else "#8FA0B6"
    g = ['<g transform="translate(%.1f %.1f) rotate(%.1f)" opacity="%.2f">'
         % (c[0], c[1], ang, opacity)]
    # handle / bar
    g.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" '
             'fill="%s" stroke="%s" stroke-width="2"/>'
             % (-bar_half, -bar_h / 2, bar_half * 2, bar_h, bar_h / 2, BAR, WHITE))
    for k in range(-2, 3):
        g.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
                 'stroke-width="0.9" opacity="0.75"/>'
                 % (k * 4.2, -bar_h / 2 + 0.6, k * 4.2, bar_h / 2 - 0.6, "#8FA0B6"))
    # plates + collars
    for side in (-1, 1):
        for i in range(plates):
            x0 = side * (bar_half + 0.5) + (side * i * (plate_w + gap)) - (plate_w / 2 if side > 0 else -plate_w / 2)
            if side < 0:
                x0 = x0 - plate_w
            g.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1.8" '
                     'fill="%s" stroke="%s" stroke-width="1.6"/>'
                     % (x0, -plate_h / 2, plate_w, plate_h, plate_fill, plate_edge))
        outer = side * (bar_half + 0.5 + plates * (plate_w + gap))
        g.append('<rect x="%.1f" y="-3.8" width="4.4" height="7.6" rx="1.6" fill="%s"/>'
                 % (min(outer, outer - side * 4.4), "#7C8CA3"))
    g.append("</g>")
    return "".join(g)


def ground(x=180, y=GROUND, w=180, color="#E4EAF2"):
    return ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="7" fill="%s"/>'
            % (x, y, w / 2.0, color))


def muscle(a, b, w=17, color=ORANGE, spread=0.5, opacity=0.92, bulge=1.0, rot_off=0):
    """Orange 'worked muscle' badge along a segment (a = proximal end)."""
    mx = a[0] + (b[0] - a[0]) * spread
    my = a[1] + (b[1] - a[1]) * spread
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + rot_off
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    rx = max(9.0, L * 0.33)
    return ('<g transform="translate(%.1f %.1f) rotate(%.1f)">'
            '<ellipse cx="0" cy="0" rx="%.1f" ry="%.1f" fill="%s" opacity="%.2f" '
            'stroke="%s" stroke-width="2"/>'
            '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" opacity="0.38"/></g>'
            % (mx, my, ang, rx * bulge, w / 2.0, color, opacity, WHITE,
               -rx * 0.3, -1.2, rx * 0.40, w / 5.2, WHITE))


def curve_arrow(p0, p2, bulge=(0, 0), color=BLUE, width=3.0, dash="8 6",
                head_len=8.0, dot=True):
    c = ((p0[0] + p2[0]) / 2.0 + bulge[0], (p0[1] + p2[1]) / 2.0 + bulge[1])
    ux, uy = _u(p2[0] - c[0], p2[1] - c[1])
    px, py = -uy, ux
    tri = ("%.2f,%.2f %.2f,%.2f %.2f,%.2f" %
           (p2[0], p2[1],
            p2[0] - ux * head_len - px * head_len * 0.55,
            p2[1] - uy * head_len - py * head_len * 0.55,
            p2[0] - ux * head_len + px * head_len * 0.55,
            p2[1] - uy * head_len + py * head_len * 0.55))
    d = "M %.2f %.2f Q %.2f %.2f %.2f %.2f" % (p0[0], p0[1], c[0], c[1], p2[0], p2[1])
    out = ('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" '
           'stroke-linecap="round" stroke-dasharray="%s"/>' % (d, color, width, dash))
    out += '<polygon points="%s" fill="%s"/>' % (tri, color)
    if dot:
        out += '<circle cx="%.2f" cy="%.2f" r="3.4" fill="%s"/>' % (p0[0], p0[1], color)
    return out


def straight_arrow(p0, p1, color=BLUE, width=3.0, dash="8 6", head_len=8.0, dot=True):
    ux, uy = _u(p1[0] - p0[0], p1[1] - p0[1])
    px, py = -uy, ux
    tri = ("%.2f,%.2f %.2f,%.2f %.2f,%.2f" %
           (p1[0], p1[1],
            p1[0] - ux * head_len - px * head_len * 0.55,
            p1[1] - uy * head_len - py * head_len * 0.55,
            p1[0] - ux * head_len + px * head_len * 0.55,
            p1[1] - uy * head_len + py * head_len * 0.55))
    out = ('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" '
           'stroke-width="%.1f" stroke-linecap="round" stroke-dasharray="%s"/>'
           % (p0[0], p0[1], p1[0], p1[1], color, width, dash))
    out += '<polygon points="%s" fill="%s"/>' % (tri, color)
    if dot:
        out += '<circle cx="%.2f" cy="%.2f" r="3.4" fill="%s"/>' % (p0[0], p0[1], color)
    return out


def rotation_arc(c, r, a0, a1, color=BLUE, width=3.0, dash="8 6", dot=True):
    """Arc around c from angle a0 to a1 (degrees, 0 = +x, clockwise positive)."""
    def pt(a):
        return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))
    p0, p1 = pt(a0), pt(a1)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    d = "M %.2f %.2f A %.2f %.2f 0 %d %d %.2f %.2f" % (p0[0], p0[1], r, r, large,
                                                       sweep, p1[0], p1[1])
    # tangent at end
    ta = math.radians(a1 + (90 if a1 > a0 else -90))
    ux, uy = math.cos(ta), math.sin(ta)
    px, py = -uy, ux
    hl = 8.0
    tri = ("%.2f,%.2f %.2f,%.2f %.2f,%.2f" %
           (p1[0], p1[1], p1[0] - ux * hl - px * hl * 0.55, p1[1] - uy * hl - py * hl * 0.55,
            p1[0] - ux * hl + px * hl * 0.55, p1[1] - uy * hl + py * hl * 0.55))
    out = ('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" '
           'stroke-linecap="round" stroke-dasharray="%s"/>' % (d, color, width, dash))
    out += '<polygon points="%s" fill="%s"/>' % (tri, color)
    if dot:
        out += '<circle cx="%.2f" cy="%.2f" r="3.2" fill="%s"/>' % (p0[0], p0[1], color)
    return out


def txt(x, y, s, size=12, fill=INK, anchor="middle", weight="700", ls=None):
    l = ' letter-spacing="%.1f"' % ls if ls else ""
    esc = (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return ('<text x="%.1f" y="%.1f" font-family="Inter, \'Segoe UI\', Helvetica, '
            'Arial, sans-serif" font-size="%.1f" font-weight="%s" fill="%s" '
            'text-anchor="%s"%s>%s</text>' % (x, y, size, weight, fill, anchor, l, esc))


def chip(x, y, s, fill=BLUE, color=WHITE, size=10.0):
    w = len(s) * size * 0.60 + 16
    return ('<g><rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="9" fill="%s"/>'
            '%s</g>' % (x - w / 2.0, y - 9, w, fill,
                        txt(x, y + 3.6, s, size, color, weight="700")))


def leader(x1, y1, x2, y2, color="#B9C6D6", dot=True):
    out = ('<path d="M %.1f %.1f L %.1f %.1f" stroke="%s" stroke-width="1.4" '
           'stroke-dasharray="3.5 3.5"/>' % (x1, y1, x2, y2, color))
    if dot:
        out += '<circle cx="%.1f" cy="%.1f" r="2.8" fill="%s"/>' % (x1, y1, color)
    return out


# ---------------------------------------------------------------- props
def chair(x, seat_y, w=96, back_h=96, side="right", color="#C3CEDC"):
    """Side-view chair; x = front edge, seat top at seat_y."""
    p = ['<rect x="%.1f" y="%.1f" width="%.1f" height="9" rx="4.5" fill="%s"/>'
         % (x, seat_y, w, color)]
    for lx in (x + 7, x + w - 15):
        p.append('<rect x="%.1f" y="%.1f" width="8" height="%.1f" rx="4" fill="%s"/>'
                 % (lx, seat_y + 8, GROUND - seat_y - 8, color))
    bx = x + w - 8 if side == "right" else x
    p.append('<rect x="%.1f" y="%.1f" width="8" height="%.1f" rx="4" fill="%s"/>'
             % (bx, seat_y - back_h, back_h, color))
    for i in range(2):
        by = seat_y - back_h + 12 + i * 24
        p.append('<rect x="%.1f" y="%.1f" width="26" height="6" rx="3" fill="#D3DCE7"/>'
                 % (bx - 26 if side == "right" else bx + 8, by))
    return "".join(p)


def bench_top(x, y, w=170, color="#C3CEDC"):
    p = ['<rect x="%.1f" y="%.1f" width="%.1f" height="11" rx="5.5" fill="%s"/>'
         % (x, y, w, color)]
    for lx in (x + 12, x + w - 20):
        p.append('<rect x="%.1f" y="%.1f" width="8" height="%.1f" rx="4" fill="%s"/>'
                 % (lx, y + 10, GROUND - y - 10, color))
    return "".join(p)


def wall_hint(side="left"):
    return ""


def panel(i, caption, body_svg, w=W, badge=None):
    out = [txt(w / 2.0, 22, caption.upper(), 11.5, MUTED, weight="800", ls=1.7)]
    out.append(body_svg)
    if badge:
        bw = len(badge) * 10 * 0.60 + 18
        out.append('<rect x="12" y="462" width="%.1f" height="20" rx="10" '
                   'fill="#E8EEF6"/>' % bw)
        out.append(txt(12 + bw / 2.0, 476, badge, 10, "#334155", weight="800"))
    return ('<g transform="translate(%.1f 0)">%s</g>' % (i * (w + 16), "".join(out)))


def shift(parts, dx=0.0, dy=0.0):
    return '<g transform="translate(%.2f %.2f)">%s</g>' % (dx, dy, parts)


def fit(parts, scale=0.88, cx=180.0, cy=418.0):
    """Scale a figure about its feet (for poses that need extra head-room)."""
    return ('<g transform="translate(%.2f %.2f) scale(%.3f) translate(%.2f %.2f)">%s</g>'
            % (cx, cy, scale, -cx, -cy, parts))


def two_panel(left, right, cap_l="Start", cap_r="Finish", badge_l=None,
              badge_r=None, note_l="", note_r="", h=H, crop=None):
    """crop=(x, y, w, h) tightens the view box (used for the compact popup art)."""
    tw = W * 2 + 16
    vb = "%d %d %d %d" % (crop if crop else (0, 0, tw, h))
    return "".join([
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="100%%" '
        'class="fig" role="img">' % vb,
        '<rect width="%d" height="%d" rx="12" fill="#F8FAFC"/>' % (tw, h),
        '<line x1="%.1f" y1="30" x2="%.1f" y2="%d" stroke="#E2E8F0" stroke-width="2" '
        'stroke-dasharray="2 9"/>' % (W + 8, W + 8, h - 14),
        panel(0, cap_l, left + note_l, badge=badge_l),
        panel(1, cap_r, right + note_r, badge=badge_r),
        "</svg>"])


# ------------------------------------------------------------- annotations
def ann(x1, y1, x2, y2, label, color="#0F172A", size=10.5, anchor=None,
        bg=WHITE, weight="700", shape="pill"):
    """Callout: dot at (x1,y1), dashed leader to (x2,y2), label boxed there."""
    anchor = anchor or ("start" if x2 >= x1 else "end")
    tw = len(label) * size * 0.56
    bx = x2 if anchor == "start" else x2 - tw - 12
    by = y2 - 15
    out = [leader(x1, y1, x2, y2, "#9FB0C4")]
    if shape == "pill":
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="20" rx="10" '
                   'fill="%s" stroke="#DCE4EE" stroke-width="1.2"/>'
                   % (bx - 4, by, tw + 12, bg))
    out.append(txt(x2, y2 + 4 if anchor == "start" else y2 + 4, label, size,
                   color, anchor=anchor, weight=weight))
    return "".join(out)


def tag(x, y, label, color="#0E7490", bg="#E0F7FA", size=10.0):
    w = len(label) * size * 0.58 + 14
    return ('<rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="9" fill="%s" '
            'stroke="%s" stroke-width="1"/>%s'
            % (x - w / 2, y - 9, w, bg, color,
               txt(x, y + 3.5, label, size, color, weight="800")))


def num_badge(x, y, n, color="#2563EB", r=9.5):
    return ('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>%s'
            % (x, y, r, color, txt(x, y + 3.6, str(n), 11, WHITE, weight="800")))


def guide_line(x1, y1, x2, y2, color="#94A3B8", dash="5 5", w=1.6):
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
            'stroke-width="%.1f" stroke-dasharray="%s"/>'
            % (x1, y1, x2, y2, color, w, dash))


def arc_pivot(c, r, a0, a1, color="#F97316", w=2.4):
    """Small solid arc to mark a pivot/joint."""
    def pt(a):
        return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))
    p0, p1 = pt(a0), pt(a1)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    return ('<path d="M %.2f %.2f A %.2f %.2f 0 %d %d %.2f %.2f" fill="none" '
            'stroke="%s" stroke-width="%.1f" stroke-linecap="round" opacity="0.9"/>'
            % (p0[0], p0[1], r, r, large, sweep, p1[0], p1[1], color, w))
