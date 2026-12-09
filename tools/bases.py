"""Reusable human bases (front, side, seated) — silhouette style."""
import math
from figure_lib import (INK, DARK, DARKER, MID, FAR, ORANGE, ORANGE_D, BLUE, STEEL,
                        BAR, IRON, WHITE, MUTED, GROUND, body, capsule, blob, head,
                        hand, dumbbell, muscle, smooth, txt, chip)

# vertical layout (px)  crown 28, shoulder 96, hip 226, knee 318, ankle 392, sole 418
CROWN, CHIN, SHOULDER = 28.0, 64.0, 96.0
WAIST, HIP, KNEE, ANKLE, SOLE = 186.0, 226.0, 318.0, 392.0, 418.0
HEAD_R = 18.5

# seam colour used for internal anatomy lines
SEAM = "#41546E"


def _norm(dx, dy):
    L = math.hypot(dx, dy) or 1.0
    return dx / L, dy / L


# =============================================================== FRONT VIEW
def front(elbows=None, wrists=None, hands_ang=(0, 0), plates=(3, 3), db_ang=(0, 0),
          show_db=(True, True), light=(False, False), head_tilt=0.0, hip=0.0,
          chest_out=0.0, legs=None, feet=None, shoulders=None, torso=True,
          arm_w=(21, 16), fore_w=(16, 11.5), show_muscles=(), far_opacity=1.0,
          db_scale=1.0, dumbbell_side=(True, True), upper_vis=(True, True),
          fore_vis=(True, True), torso_lean=0.0, torso_lift=0.0):
    """Front view figure, arms symmetric unless elbows/wrists given."""
    c = 180.0 + hip * 0.5
    p = []
    # ---- legs
    hipL, hipR = (c - 15, HIP), (c + 15, HIP)
    if legs:
        (knL, anL), (knR, anR) = legs
    else:
        knL, anL = (c - 17, KNEE), (c - 21, ANKLE)
        knR, anR = (c + 17, KNEE), (c + 21, ANKLE)
    for hp, kn, an, ft in [(hipL, knL, anL, (feet or (None, None))[0]),
                           (hipR, knR, anR, (feet or (None, None))[1])]:
        p.append(capsule(hp, kn, 31, DARK, w2=20, halo=5.5))
        p.append(capsule(kn, an, 20, DARK, w2=12.5, halo=5.5))
        fx, fy = ft if ft else (an[0] + 2, SOLE - 8)
        sgn = -1 if an[0] < c else 1
        p.append('<rect x="%.1f" y="%.1f" width="24" height="16" rx="7" fill="%s" '
                 'transform="rotate(%.1f %.1f %.1f)"/>'
                 % (fx - 12 + sgn * 1, fy - 7, DARK, sgn * -4, fx, fy))
        p.append('<rect x="%.1f" y="%.1f" width="26" height="5" rx="2.5" fill="%s" '
                 'opacity="0.65" transform="rotate(%.1f %.1f %.1f)"/>'
                 % (fx - 13 + sgn * 1, fy + 5, MID, sgn * -4, fx, fy))

    # ---- torso
    if torso:
        co = chest_out
        tp = [(c - 16, 82), (c - 32 - co, 100), (c - 37 - co, 124), (c - 29, 150),
              (c - 23, 174), (c - 26, 200), (c - 24, 222), (c, 230),
              (c + 24, 222), (c + 26, 200), (c + 23, 174), (c + 29, 150),
              (c + 37 + co, 124), (c + 32 + co, 100), (c + 16, 82)]
        # slight side bend: upper body pivots around the hip line
        if torso_lean:
            a = math.radians(torso_lean)
            ca, sa = math.cos(a), math.sin(a)
            pivot = (c, 226 + torso_lift)
            tp = [((x - pivot[0]) * ca - (y - pivot[1]) * sa + pivot[0],
                   (x - pivot[0]) * sa + (y - pivot[1]) * ca + pivot[1])
                  for (x, y) in tp]
        p.append(body(tp, DARK))
        # pec creases
        for dy in (0, 4):
            p.append('<path d="M %.1f %.1f q 13 8 26 0" fill="none" stroke="%s" '
                     'stroke-width="2.2" opacity="0.55" stroke-linecap="round"/>'
                     % (c - 13, 122 + dy, SEAM))
        p.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
                 'stroke-width="2" opacity="0.45"/>' % (c, 130, c, 196, SEAM))
        for i, yy in enumerate((152, 166, 180)):
            w = 15 - i * 1.3
            p.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
                     'stroke-width="1.7" opacity="0.38"/>' % (c - w, yy, c + w, yy, SEAM))
        p.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
                 'stroke-width="1.7" opacity="0.38"/>' % (c - 2, 142, c - 2, 188, SEAM))
        # v-taper lat hint
        p.append('<path d="M %.1f %.1f q -7 26 -1 46" fill="none" stroke="%s" '
                 'stroke-width="1.8" opacity="0.3"/>' % (c - 27, 112, SEAM))
        p.append('<path d="M %.1f %.1f q 7 26 1 46" fill="none" stroke="%s" '
                 'stroke-width="1.8" opacity="0.3"/>' % (c + 27, 112, SEAM))
    # ---- neck + traps + head (shifted with lean, rotated about the hip)
    a = math.radians(torso_lean)
    ca, sa = math.cos(a), math.sin(a)
    pv = (c, 226 + torso_lift)

    def R(pt):
        return ((pt[0] - pv[0]) * ca - (pt[1] - pv[1]) * sa + pv[0],
                (pt[0] - pv[0]) * sa + (pt[1] - pv[1]) * ca + pv[1])
    neck = [R((c, 60)), R((c, 98))]
    p.append(capsule(neck[0], neck[1], 18, DARK, w2=23))
    for sgn in (-1, 1):
        trap = [R((c + sgn * 11, 84)), R((c + sgn * 30, 98)), R((c + sgn * 36, 106)),
                R((c + sgn * 30, 114)), R((c + sgn * 4, 110))]
        p.append(body(trap, DARK))
    p.append(head(R((c, 46)), tilt=head_tilt, r=HEAD_R, face=0))

    # ---- arms
    shL, shR = shoulders if shoulders else ((c - 42, 108), (c + 42, 108))
    elL, wrL = elbows[0], wrists[0]
    elR, wrR = elbows[1], wrists[1]
    for idx, (sh, el, wr, ang, dbang, sdb, lt, pl) in enumerate((
            (shL, elL, wrL, hands_ang[0], db_ang[0], show_db[0], light[0], plates[0]),
            (shR, elR, wrR, hands_ang[1], db_ang[1], show_db[1], light[1], plates[1]))):
        sgn = -1 if sh[0] < c else 1
        if upper_vis[idx]:
            p.append(capsule(sh, el, arm_w[0], DARK, w2=arm_w[1], halo=5.5))
        if fore_vis[idx]:
            p.append(capsule(el, wr, fore_w[0], DARK, w2=fore_w[1], halo=5.5))
        # deltoid seam (insertion line)
        p.append('<path d="M %.1f %.1f q %.1f %.1f %.1f %.1f" fill="none" stroke="%s" '
                 'stroke-width="1.8" opacity="0.45" stroke-linecap="round"/>'
                 % (sh[0] - sgn * 11, sh[1] + 16, sgn * 4, 10, sgn * 12, 16, SEAM))
        p.append(hand(wr, ang, 7.0, DARK))
        if sdb:
            p.append(dumbbell(wr, dbang, plates=pl,
                              plate_h=23 * db_scale, plate_w=6.4 * db_scale,
                              bar_half=13 * db_scale, bar_h=4.6 * db_scale, light=lt))
    out = "".join(p)
    # muscle badges on top
    for m in show_muscles:
        out += _front_muscle(m, dict(shL=shL, shR=shR, elL=elL, elR=elR,
                                     wrL=wrL, wrR=wrR, c=c))
    return out, dict(c=c, shL=shL, shR=shR, elL=elL, elR=elR, wrL=wrL, wrR=wrR,
                     head=(c, 46))


def _front_muscle(kind, A):
    if kind.startswith("bicep"):
        side = kind[-1]
        sh, el = (A["shL"], A["elL"]) if side == "L" else (A["shR"], A["elR"])
        return muscle(sh, el, w=15, spread=0.62)
    if kind.startswith("tri"):
        side = kind[-1]
        sh, el = (A["shL"], A["elL"]) if side == "L" else (A["shR"], A["elR"])
        m = muscle(sh, el, w=15, spread=0.66)
        return m
    if kind.startswith("delt"):
        side = kind[-1]
        sh = A["shL"] if side == "L" else A["shR"]
        return ('<ellipse cx="%.1f" cy="%.1f" rx="11" ry="12" fill="%s" opacity="0.92" '
                'stroke="%s" stroke-width="2"/>'
                % (sh[0], sh[1] - 4, ORANGE, WHITE))
    if kind.startswith("fore"):
        side = kind[-1]
        el, wr = (A["elL"], A["wrL"]) if side == "L" else (A["elR"], A["wrR"])
        return muscle(el, wr, w=13, spread=0.5)
    return ""


# ================================================================ SIDE VIEW
def side(shoulder=(156, 100), elbow=(150, 172), wrist=(158, 228), hand_ang=0,
         db_ang=0, plates=3, show_db=True, light=False, far_arm=None,
         hip=(164, 226), knee=(160, 318), ankle=(156, 392), foot=(150, 410),
         torso_lean=0.0, head_tilt=0.0, hide_near_arm=False, near_arm_width=(21, 16),
         far_leg=None, show_foot=True, db_scale=1.0, torso_only=False,
         head_pos=None, neck_tilt=0.0, far_arm_visible=True, far_leg_visible=True):
    """Side view facing LEFT (-x)."""
    p = []
    # ------------------------------------------------------------- far arm
    if far_arm:
        fe, fw = far_arm
        if far_arm_visible:
            p.append(capsule((shoulder[0] + 15, shoulder[1]),
                             (fe[0] + 15, fe[1]), 18, FAR, w2=13.5, halo=6))
            p.append(capsule((fe[0] + 15, fe[1]), (fw[0] + 15, fw[1]), 13.5, FAR,
                             w2=9.5, halo=6))
            p.append(hand((fw[0] + 15, fw[1]), hand_ang, 6.4, FAR, halo=5))
        if show_db:
            p.append(dumbbell((fw[0] + 15, fw[1]), db_ang, plates=plates,
                              plate_h=23 * db_scale, plate_w=6.4 * db_scale,
                              bar_half=13 * db_scale, bar_h=4.6 * db_scale))
    # ------------------------------------------------------------- far leg
    if far_leg_visible:
        fh = (hip[0] + 17, hip[1])
        fk, fa = far_leg if far_leg else ((knee[0] + 19, knee[1]), (ankle[0] + 19, ankle[1]))
        p.append(capsule(fh, fk, 26, FAR, w2=19, halo=6))
        p.append(capsule(fk, fa, 19, FAR, w2=12.5, halo=6))
        if show_foot:
            p.append('<ellipse cx="%.1f" cy="%.1f" rx="13" ry="7.5" fill="%s" '
                     'stroke="%s" stroke-width="4"/>' % (fa[0] - 7, SOLE - 7, FAR, WHITE))
    # --------------------------------------------------------------- torso
    cx = shoulder[0]
    lean = torso_lean
    hx, hy = hip
    torso = [
        (cx + 7 + lean * 0.2, 82),          # top of trap
        (cx - 15 + lean * 0.2, 96),         # front delt top
        (cx - 24 + lean * 0.5, 122),        # chest front
        (cx - 17 + lean * 0.85, 162),       # waist front
        (hx - 15, hy - 12),
        (hx - 5, hy + 11),                  # seat
        (hx + 25, hy + 5),
        (cx + 25 + lean, 168),
        (cx + 23 + lean * 0.5, 110),
        (cx + 14, 82),
    ]
    p.append(body(torso, DARK))
    # pec seam + lat seam
    p.append('<path d="M %.1f %.1f q 10 6 3 15" fill="none" stroke="%s" stroke-width="2" '
             'opacity="0.5" stroke-linecap="round"/>' % (cx - 22, 118, SEAM))
    p.append('<path d="M %.1f %.1f q 11 24 7 46" fill="none" stroke="%s" stroke-width="1.8" '
             'opacity="0.35" stroke-linecap="round"/>' % (cx + 11, 112, SEAM))
    # ---------------------------------------------------------- neck + head
    p.append(capsule((cx + 7, 62), (cx + 7, 94), 18, DARK, w2=21))
    hp = head_pos if head_pos else (cx + 4, 46)
    p.append(head(hp, tilt=head_tilt, r=HEAD_R, face=-1))
    # ------------------------------------------------------------ near leg
    p.append(capsule(hip, knee, 31, DARK, w2=20, halo=5.5))
    p.append(capsule(knee, ankle, 20, DARK, w2=12.5, halo=5.5))
    if show_foot:
        p.append('<ellipse cx="%.1f" cy="%.1f" rx="13.5" ry="7.5" fill="%s"/>'
                 % (foot[0], foot[1], DARK))
    # --------------------------------------------------- near arm + deltoid
    if not hide_near_arm:
        p.append(capsule(shoulder, elbow, near_arm_width[0], DARK, w2=near_arm_width[1], halo=5.5))
        p.append(capsule(elbow, wrist, 16, DARK, w2=11.5, halo=5.5))
        if show_db:
            p.append(dumbbell(wrist, db_ang, plates=plates, plate_h=23 * db_scale,
                              plate_w=6.4 * db_scale, bar_half=13 * db_scale,
                              bar_h=4.6 * db_scale, light=light))
        p.append(hand(wrist, hand_ang, 7.0, DARK))
    p.append('<path d="M %.1f %.1f q 9 9 5 20" fill="none" stroke="%s" stroke-width="1.8" '
             'opacity="0.45" stroke-linecap="round"/>'
             % (shoulder[0] - 12, shoulder[1] + 10, SEAM))
    return "".join(p), dict(shoulder=shoulder, elbow=elbow, wrist=wrist, head=hp,
                            hip=hip, knee=knee, ankle=ankle, cx=cx)


# ============================================================= SEATED (side)
def seated(shoulder=(150, 188), elbow=(150, 252), wrist=(158, 306), hand_ang=0,
           db_ang=-90, plates=3, show_db=True, light=False, lean=0.0,
           seat_y=292, seat_back=250, far_arm=None, hide_near_arm=False,
           near_arm_width=(21, 16), show_chair=True, hide_legs=False,
           db_scale=1.0, torso_dx=0.0, db_face=1.0):
    """Seated side view facing LEFT: thighs go forward (toward -x), shins down."""
    p = []
    cx = shoulder[0]
    hip = (seat_back - 44, seat_y - 9)
    knee = (hip[0] - 74, seat_y - 8)
    ankle = (knee[0] + 24, ANKLE)
    # ---------------------------------------------------------- far arm
    if far_arm:
        fe, fw = far_arm
        p.append(capsule((shoulder[0] + 22, shoulder[1] + 4), (fe[0] + 22, fe[1] + 4),
                         18, FAR, w2=13.5, halo=6))
        p.append(capsule((fe[0] + 22, fe[1] + 4), (fw[0] + 22, fw[1] + 4), 13.5, FAR,
                         w2=9.5, halo=6))
        p.append(hand((fw[0] + 22, fw[1] + 4), hand_ang, 6.4, FAR, halo=5))
        if show_db:
            p.append(dumbbell((fw[0] + 22, fw[1] + 4), db_ang, plates=plates,
                              plate_h=23 * db_scale, plate_w=6.4 * db_scale,
                              bar_half=13 * db_scale))
    # ------------------------------------------------------------- chair
    if show_chair:
        p.append('<rect x="%.1f" y="%.1f" width="%.1f" height="10" rx="5" fill="#C3CEDC"/>'
                 % (hip[0] - 16, seat_y, 104))
        for lx in (hip[0] - 8, hip[0] + 62):
            p.append('<rect x="%.1f" y="%.1f" width="8" height="%.1f" rx="4" fill="#C3CEDC"/>'
                     % (lx, seat_y + 9, SOLE - seat_y - 9))
        p.append('<rect x="%.1f" y="%.1f" width="8" height="94" rx="4" fill="#C3CEDC"/>'
                 % (hip[0] + 78, seat_y - 94))
        for i in range(2):
            p.append('<rect x="%.1f" y="%.1f" width="30" height="6" rx="3" fill="#D3DCE7"/>'
                     % (hip[0] + 48, seat_y - 88 + i * 26))
    # ------------------------------------------------------------- torso
    # torso built in a local frame: origin = hip, axis = hip -> shoulder
    sx, sy = shoulder
    ux, uy = _norm(sx - hip[0], sy - hip[1])
    px, py = -uy, ux
    L = math.hypot(sx - hip[0], sy - hip[1])

    def T(a, b):
        return (hip[0] + ux * a * L + px * b, hip[1] + uy * a * L + py * b)
    torso = [T(0.02, 21), T(0.34, 19), T(0.70, 21), T(0.98, 15), T(1.0, -15),
             T(0.78, -23), T(0.36, -16), T(0.06, -17), T(-0.10, -3)]
    p.append(body(torso, DARK))
    p.append(blob(T(0.02, 4), 21, 19, -14, DARK))
    p.append(blob(T(0.72, 8), 15, 17, 6, DARK))
    # pec seam
    p.append('<path d="M %.1f %.1f q %.1f %.1f %.1f %.1f" fill="none" stroke="%s" '
             'stroke-width="2" opacity="0.45" stroke-linecap="round"/>'
             % (T(0.86, -12)[0], T(0.86, -12)[1], 6, 6, 3, 15, SEAM))
    # neck + head along the same axis
    p.append(capsule(T(0.98, 2), T(1.16, 3), 18, DARK, w2=19))
    hcx, hcy = T(1.34, 3)
    p.append(head((hcx, hcy), tilt=lean * 0.4, r=HEAD_R, face=-1))

    # -------------------------------------------------------------- legs
    if not hide_legs:
        p.append(capsule((hip[0] + 12, hip[1] + 3), (knee[0] + 12, knee[1] + 3), 26, FAR,
                         w2=19, halo=6))
        p.append(capsule((knee[0] + 12, knee[1] + 3), (ankle[0] + 13, ankle[1]), 19, FAR,
                         w2=11.5, halo=6))
        p.append('<ellipse cx="%.1f" cy="%.1f" rx="13" ry="7.5" fill="%s" stroke="%s" '
                 'stroke-width="4"/>' % (ankle[0] + 6, SOLE - 7, FAR, WHITE))
        p.append(capsule(hip, knee, 34, DARK, w2=21, halo=5.5))
        p.append(capsule(knee, ankle, 21, DARK, w2=12.5, halo=5.5))
        p.append('<ellipse cx="%.1f" cy="%.1f" rx="13.5" ry="7.5" fill="%s"/>'
                 % (ankle[0] - 9, SOLE - 7, DARK))
    # ------------------------------------------------------------ near arm
    if not hide_near_arm:
        p.append(capsule(shoulder, elbow, near_arm_width[0], DARK, w2=near_arm_width[1],
                         halo=5.5))
        p.append(capsule(elbow, wrist, 16, DARK, w2=11.5, halo=5.5))
        if show_db:
            p.append(dumbbell(wrist, db_ang, plates=plates, plate_h=23 * db_scale,
                              plate_w=6.4 * db_scale, bar_half=13 * db_scale,
                              bar_h=4.6 * db_scale, light=light))
        p.append(hand(wrist, hand_ang, 7.0, DARK))
    return "".join(p), dict(shoulder=shoulder, elbow=elbow, wrist=wrist, hip=hip,
                            knee=knee, ankle=ankle, cx=cx, seat_y=seat_y, head=(hcx, hcy))


# ============================================================ HINGED (side)
def hinge(shoulder=(96, 168), elbow=(112, 228), wrist=(114, 286), db_ang=-90,
          plates=3, light=False, show_db=True, hand_ang=0, hip=(206, 230),
          knee=(188, 320), ankle=(180, 392), foot=(170, 410),
          far_arm=None, far_elbow=None, far_wrist=None, near_arm_w=(21, 16),
          head_off=(-26, -2), chest_out=0.0, head_tilt=30, show_head=True, db_scale=1.0):
    """Bent-over hinge, side view facing LEFT with the hips pushed back."""
    p = []
    # far arm (hanging) behind body
    if far_elbow and far_wrist:
        p.append(capsule((shoulder[0] + 22, shoulder[1] + 8), (far_elbow[0] + 22, far_elbow[1]),
                         18, FAR, w2=13.5, halo=6))
        p.append(capsule((far_elbow[0] + 22, far_elbow[1]), (far_wrist[0] + 22, far_wrist[1]),
                         13.5, FAR, w2=9.5, halo=6))
        p.append(hand((far_wrist[0] + 22, far_wrist[1]), hand_ang, 6.4, FAR, halo=5))
        if show_db:
            p.append(dumbbell((far_wrist[0] + 22, far_wrist[1]), db_ang, plates=plates,
                              plate_h=23 * db_scale, plate_w=6.4 * db_scale,
                              bar_half=13 * db_scale))
    # legs
    p.append(capsule((hip[0] + 22, hip[1] + 4), (knee[0] + 26, knee[1]), 27, FAR,
                     w2=19, halo=6))
    p.append(capsule((knee[0] + 26, knee[1]), (ankle[0] + 26, ankle[1]), 19, FAR,
                     w2=12.5, halo=6))
    p.append('<ellipse cx="%.1f" cy="%.1f" rx="13" ry="7.5" fill="%s" stroke="%s" '
             'stroke-width="4"/>' % (ankle[0] + 19, SOLE - 7, FAR, WHITE))
    p.append(capsule(hip, knee, 32, DARK, w2=21, halo=5.5))
    p.append(capsule(knee, ankle, 21, DARK, w2=13, halo=5.5))
    p.append('<ellipse cx="%.1f" cy="%.1f" rx="13.5" ry="7.5" fill="%s"/>'
             % (foot[0], foot[1], DARK))
    # torso: tapered bar from hip to shoulder + chest swelling
    sx, sy = shoulder
    hx, hy = hip
    p.append(capsule((hx + 4, hy + 8), (sx + 8, sy + 4), 44, DARK, w2=46, halo=6))
    # glute / hip mass
    p.append(blob((hx + 4, hy + 1), 22, 20, -18, DARK))
    # deltoid / upper-back mass
    p.append(blob((sx + 14, sy + 10), 16, 18, -28, DARK))
    # trapezius ridge towards the neck
    p.append(body([(sx + 2, sy - 2), (sx + 26, sy + 6), (sx + 30, sy + 20),
                   (sx + 4, sy + 12)], DARK))
    # seam: spine + lat
    p.append('<path d="M %.1f %.1f Q %.1f %.1f %.1f %.1f" fill="none" stroke="%s" '
             'stroke-width="2" opacity="0.35"/>'
             % (hx + 2, hy + 4, (hx + sx) / 2 - 4, (hy + sy) / 2 - 12, sx + 10, sy + 2, SEAM))
    # neck + head
    hcx, hcy = sx + head_off[0], sy + head_off[1]
    if show_head:
        p.append(capsule((sx + 4, sy - 2), (hcx + 14, hcy + 2), 20, DARK, w2=17))
        p.append(head((hcx, hcy), tilt=head_tilt, r=HEAD_R + 2.5, face=-1))
    # near arm
    p.append(capsule(shoulder, elbow, near_arm_w[0], DARK, w2=near_arm_w[1], halo=5.5))
    p.append(capsule(elbow, wrist, 16, DARK, w2=11.5, halo=5.5))
    if show_db:
        p.append(dumbbell(wrist, db_ang, plates=plates, plate_h=23 * db_scale,
                          plate_w=6.4 * db_scale, bar_half=13 * db_scale, light=light))
    p.append(hand(wrist, hand_ang, 7.0, DARK))
    return "".join(p), dict(shoulder=shoulder, elbow=elbow, wrist=wrist, hip=hip,
                            knee=knee, ankle=ankle, head=(hcx, hcy))
