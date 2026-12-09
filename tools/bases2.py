"""Extra poses for the circuit sheet: 3/4 view, floor (lying), bench-supported.

Same silhouette language as bases.py: white halo around limbs that overlap the
body, far-side limbs in FAR grey drawn first.
"""
import math
from figure_lib import (INK, DARK, MID, FAR, ORANGE, ORANGE_D, BLUE, WHITE, STEEL,
                        IRON, body, capsule, blob, head, hand, dumbbell, smooth,
                        ground, GROUND, txt)
from bases import SEAM, _norm, HEAD_R, SOLE, ANKLE, HIP, KNEE

SH_Y = 104


# --------------------------------------------------------------- bench prop
def bench_box(x, y, w=118, h=20, color="#B6C2D1", legs=True):
    out = ['<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="7" fill="%s"/>'
           % (x, y, w, h, color)]
    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="7" rx="3.5" fill="#CBD5E1"/>'
               % (x + 3, y + 2, w - 6))
    if legs:
        for lx in (x + 10, x + w - 18):
            out.append('<rect x="%.1f" y="%.1f" width="8" height="%.1f" rx="4" fill="%s"/>'
                       % (lx, y + h - 2, SOLE - y - h + 2, color))
    return "".join(out)


def floor_line(y=SOLE, x0=24, x1=336, color="#DCE4EE"):
    return ('<rect x="%d" y="%.1f" width="%d" height="5" rx="2.5" fill="%s"/>'
            % (x0, y, x1 - x0, color))


# ------------------------------------------------------------------ 3/4 view
def three_quarter(elbows=None, wrists=None, db_ang=(0, 0), plates=(3, 3),
                  show_db=(True, True), hand_ang=(0, 0), show_muscles=(),
                  head_tilt=0.0, torso_twist=8.0, bend=0.0, knee_bend=0.0,
                  near_w=(21, 16), far_w=(19, 15), db_scale=1.0,
                  legs_spread=0.0, extra="", shoulders=None):
    """Front view rotated ~20 degrees so the near-side arm reads clearly.

    bend/knee_bend in px (drawing units) - used for the standing hinge of the row.
    """
    c = 176.0
    p = []
    hipL, hipR = (c - 15 + legs_spread, HIP), (c + 15, HIP)
    knL, anL = (c - 17 + legs_spread, KNEE - knee_bend), (c - 20 + legs_spread, ANKLE)
    knR, anR = (c + 18, KNEE - knee_bend), (c + 22, ANKLE)
    for hp, kn, an, dx in [(hipL, knL, anL, -12), (hipR, knR, anR, 12)]:
        p.append(capsule(hp, kn, 31, DARK, w2=20, halo=5.5))
        p.append(capsule(kn, an, 20, DARK, w2=12.5, halo=5.5))
        p.append('<rect x="%.1f" y="%.1f" width="25" height="16" rx="7.5" fill="%s" '
                 'transform="rotate(%.1f %.1f %.1f)"/>'
                 % (an[0] - 12.5 + dx * 0.1, SOLE - 21, DARK, dx * 0.3, an[0], SOLE - 13))
        p.append('<rect x="%.1f" y="%.1f" width="26" height="5" rx="2.5" fill="%s" '
                 'opacity="0.55"/>' % (an[0] - 13 + dx * 0.1, SOLE - 8, MID))
    # torso: narrower than a front view, chest pushed to the far side
    tw = torso_twist
    tp = [(c - 15 - tw * 0.2, 82 - bend), (c - 30 - tw * 0.5, 100 - bend),
          (c - 34 - tw * 0.7, 124 - bend * 0.8), (c - 27, 150 - bend * 0.6),
          (c - 22, 174 - bend * 0.3), (c - 25, 200), (c - 23, 222), (c, 230),
          (c + 24, 222), (c + 27, 200), (c + 24, 174 - bend * 0.3),
          (c + 29, 150 - bend * 0.6), (c + 35 - tw * 0.2, 124 - bend * 0.8),
          (c + 27 - tw * 0.3, 100 - bend), (c + 13 - tw * 0.2, 82 - bend)]
    p.append(body(tp, DARK))
    for dy in (0, 5):
        p.append('<path d="M %.1f %.1f q 12 8 24 0" fill="none" stroke="%s" '
                 'stroke-width="2.2" opacity="0.5" stroke-linecap="round"/>'
                 % (c - 12, 122 + dy - bend * 0.8, MID))
    p.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
             'stroke-width="1.9" opacity="0.42"/>'
             % (c, 130 - bend * 0.8, c, 196 - bend * 0.2, MID))
    for i, yy in enumerate((152, 166, 180)):
        w = 14 - i
        p.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
                 'stroke-width="1.6" opacity="0.34"/>'
                 % (c - w, yy - bend * 0.4, c + w, yy - bend * 0.4, MID))
    # neck + traps + head (slightly turned)
    p.append(capsule((c, 60 - bend * 1.05), (c - 1, 98 - bend), 18, DARK, w2=23))
    for sgn in (-1, 1):
        p.append(body([(c + sgn * 11, 84 - bend), (c + sgn * 29, 99 - bend),
                       (c + sgn * 34, 107 - bend), (c + sgn * 29, 114 - bend),
                       (c + sgn * 4, 110 - bend)], DARK))
    p.append(head((c - 2, 46 - bend * 1.05), tilt=head_tilt, r=HEAD_R, face=0))

    shL = shoulders[0] if shoulders else (c - 42, SH_Y - bend)
    shR = shoulders[1] if shoulders else (c + 42, SH_Y - bend)
    elL, wrL = elbows[0], wrists[0]
    elR, wrR = elbows[1], wrists[1]
    out = "".join(p)
    # far arm slightly narrower + lighter, near arm on top
    for (sh, el, wr, sgn, w_, dbang, sdb, ha) in (
            (shR, elR, wrR, 1, far_w, db_ang[1], show_db[1], hand_ang[1]),
            (shL, elL, wrL, -1, near_w, db_ang[0], show_db[0], hand_ang[0])):
        col = FAR if sgn > 0 else DARK
        out += capsule(sh, el, w_[0], col, w2=w_[1], halo=6)
        out += capsule(el, wr, w_[1] * 0.95, col, w2=w_[1] * 0.62, halo=6)
        out += hand(wr, ha, 6.8, col, halo=5)
        if sdb:
            out += dumbbell(wr, dbang, plates=plates[0 if sgn < 0 else 1],
                            plate_h=23 * db_scale, plate_w=6.4 * db_scale,
                            bar_half=13 * db_scale)
    out += extra
    return out, dict(shL=shL, shR=shR, elL=elL, elR=elR, wrL=wrL, wrR=wrR,
                     head=(c - 2, 46 - bend), c=c)


# ------------------------------------------------------------ lying on floor
def lying_floor(arm=None, plates=3, db_ang=0.0, knee_y=300, foot_x=286,
                head_x=80, show_db=True, arm_two=True, far_arm=None,
                arc=None, shoulder=(146, 346)):
    """Supine on the floor (head left, knees bent). arm = (elbow, hand) near side."""
    p = []
    # mat
    p.append('<rect x="24" y="%.1f" width="312" height="24" rx="12" fill="#E8EEF6"/>'
             % (SOLE - 2))
    p.append('<rect x="24" y="%.1f" width="312" height="5" rx="2.5" fill="#D7E1ED"/>'
             % (SOLE + 17))
    # legs
    knee = (258, knee_y)
    ankle = (foot_x, SOLE - 14)
    p.append(capsule((198, 352), knee, 31, DARK, w2=20, halo=6))
    p.append(capsule(knee, ankle, 20, DARK, w2=13, halo=6))
    p.append('<rect x="%.1f" y="%.1f" width="28" height="14" rx="7" fill="%s"/>'
             % (ankle[0] - 20, ankle[1] - 2, DARK))
    # pelvis + torso lying flat
    p.append(blob((186, 350), 30, 26, -6, DARK))
    torso = [(214, 328), (210, 360), (176, 368), (132, 366), (104, 354),
             (106, 326), (140, 316), (180, 316)]
    p.append(body(torso, DARK))
    # ribs
    p.append('<path d="M 134 336 q 22 10 44 2" fill="none" stroke="%s" '
             'stroke-width="2" opacity="0.45" stroke-linecap="round"/>' % MID)
    p.append('<path d="M 132 348 q 24 9 50 1" fill="none" stroke="%s" '
             'stroke-width="1.8" opacity="0.30" stroke-linecap="round"/>' % MID)
    # head resting on the floor
    p.append(capsule((118, 340), (98, 343), 20, DARK, w2=19))
    p.append('<ellipse cx="%d" cy="342" rx="19" ry="21" fill="%s"/>' % (head_x, DARK))
    p.append('<path d="M %d 325 q 15 -9 27 3" fill="none" stroke="%s" stroke-width="3" '
             'opacity="0.5" stroke-linecap="round"/>' % (head_x - 14, MID))
    p.append('<circle cx="%d" cy="341" r="2.6" fill="%s" opacity="0.6"/>'
             % (head_x + 14, STEEL))
    # arms
    if far_arm:
        fe, fw = far_arm
        p.append(capsule((shoulder[0] + 8, shoulder[1] - 4), fe, 19, FAR, w2=14, halo=6))
        p.append(capsule(fe, fw, 14, FAR, w2=10, halo=6))
        p.append(hand(fw, 20, 6.4, FAR, halo=5))
    if arm:
        el, ha = arm
        p.append(capsule(shoulder, el, 21, DARK, w2=16, halo=6))
        p.append(capsule(el, ha, 16, DARK, w2=11, halo=6))
        if show_db:
            p.append(dumbbell(ha, db_ang, plates=plates))
        p.append(hand(ha, 0, 6.8, DARK))
    if arc:
        p.append(arc)
    return "".join(p), dict(shoulder=shoulder, knee=knee, ankle=ankle,
                            head=(head_x, 342), arm=arm)


# ------------------------------------------------- bench-supported single arm
def bench_support(shoulder=(112, 168), elbow=(170, 182), wrist=(170, 238),
                  hip=(204, 236), knee=(184, 298), ankle=(178, 384),
                  db_ang=-90, plates=3, near_w=(21, 16), far_arm=None,
                  support_elbow=(206, 224), support_wrist=(252, 250),
                  head_off=(-18, -4), head_tilt=28, bench_y=252):
    """Standing hinge with the far hand braced on a bench (tricep kickback)."""
    p = []
    # bench behind
    p.append(bench_box(206, bench_y, 128, 17))
    # far leg
    p.append(capsule((hip[0] + 20, hip[1] + 4), (knee[0] + 24, knee[1]), 28, FAR,
                     w2=19, halo=6))
    p.append(capsule((knee[0] + 24, knee[1]), (ankle[0] + 22, ankle[1]), 19, FAR,
                     w2=12.5, halo=6))
    p.append('<rect x="%.1f" y="%.1f" width="26" height="16" rx="7.5" fill="%s" '
             'stroke="%s" stroke-width="4"/>'
             % (ankle[0] + 6, SOLE - 21, FAR, WHITE))
    fe, fw = far_arm if far_arm else (support_elbow, support_wrist)
    # near leg
    p.append(capsule(hip, knee, 32, DARK, w2=21, halo=5.5))
    p.append(capsule(knee, ankle, 21, DARK, w2=13, halo=5.5))
    p.append('<rect x="%.1f" y="%.1f" width="27" height="16" rx="7.5" fill="%s"/>'
             % (ankle[0] - 18, SOLE - 21, DARK))
    # torso: hinged forward
    sx, sy = shoulder
    hx, hy = hip
    p.append(capsule((hx + 4, hy + 8), (sx + 8, sy + 4), 44, DARK, w2=46, halo=6))
    p.append(blob((hx + 4, hy + 1), 22, 20, -18, DARK))
    p.append(blob((sx + 14, sy + 10), 16, 18, -28, DARK))
    p.append(body([(sx + 2, sy - 2), (sx + 26, sy + 6), (sx + 30, sy + 20),
                   (sx + 4, sy + 12)], DARK))
    p.append('<path d="M %.1f %.1f Q %.1f %.1f %.1f %.1f" fill="none" stroke="%s" '
             'stroke-width="2" opacity="0.35"/>'
             % (hx + 2, hy + 4, (hx + sx) / 2 - 4, (hy + sy) / 2 - 12, sx + 10, sy + 2, SEAM))
    # head
    hcx, hcy = sx + head_off[0], sy + head_off[1]
    p.append(capsule((sx + 4, sy - 2), (hcx + 14, hcy + 2), 20, DARK, w2=17))
    p.append(head((hcx, hcy), tilt=head_tilt, r=HEAD_R + 2.5, face=-1))
    # braced arm on the bench - drawn last but in the far-side grey so it reads
    # as "the other arm" while staying visible against the torso
    p.append(capsule((shoulder[0] + 26, shoulder[1] + 16), fe, 20, FAR, w2=15, halo=7))
    p.append(capsule(fe, fw, 15, FAR, w2=11, halo=7))
    p.append('<ellipse cx="%.1f" cy="%.1f" rx="9" ry="6.5" fill="%s" stroke="%s" '
             'stroke-width="2"/>' % (fw[0], fw[1], FAR, WHITE))
    # near arm
    p.append(capsule(shoulder, elbow, near_w[0], DARK, w2=near_w[1], halo=5.5))
    p.append(capsule(elbow, wrist, 16, DARK, w2=11.5, halo=5.5))
    p.append(dumbbell(wrist, db_ang, plates=plates))
    p.append(hand(wrist, 0, 7.0, DARK))
    return "".join(p), dict(shoulder=shoulder, elbow=elbow, wrist=wrist, hip=hip,
                            knee=knee, head=(hcx, hcy))
