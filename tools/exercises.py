"""The 10 exercise posture diagrams (SVG strings)."""
import math
from figure_lib import (fit, shift, INK, DARK, MID, FAR, ORANGE, ORANGE_D, BLUE, WHITE, MUTED,
                        STEEL, GROUND, W, H, two_panel, ground, txt, chip, leader,
                        guide_line, arc_pivot, curve_arrow, rotation_arc, muscle,
                        dumbbell, body, capsule, blob, smooth)
from bases import front, side, seated, hinge

SH_Y = 108
CX = 180.0
SHL, SHR = CX - 42, CX + 42
LX, RX = 104, 250          # label anchors (left / right of figure)


def L(y, s, x=LX):
    return txt(x, y, s, 10.5, INK, anchor="end", weight="700")


def Rt(y, s, x=RX):
    return txt(x, y, s, 10.5, INK, anchor="start", weight="700")


def lead(x1, y1, x2, y2):
    return leader(x1, y1, x2, y2, "#A8B8CB")


def hint(y, s, color="#64748B"):
    return txt(W / 2.0, y, s, 10.0, color, anchor="middle", weight="700")


def lbl(x1, y1, x2, y2, s, anchor):
    """Leader + wrapped label. anchor 'L' -> text ends at x2, 'R' -> starts at x2."""
    out = lead(x1, y1, x2, y2)
    if anchor == "L":
        words = s.split(" ")
        lines, cur = [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if len(test) > 14 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = test
        lines.append(cur)
        for i, ln in enumerate(lines):
            out += txt(x2, y2 - (len(lines) - 1) * 13 + i * 13 + 3.5, ln, 10.5, INK,
                       anchor="end", weight="700")
    else:
        words = s.split(" ")
        lines, cur = [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if len(test) > 14 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = test
        lines.append(cur)
        for i, ln in enumerate(lines):
            out += txt(x2, y2 - (len(lines) - 1) * 13 + i * 13 + 3.5, ln, 10.5, INK,
                       anchor="start", weight="700")
    return out


def right_label(fig_pt, y, s, x=RX):
    return lbl(fig_pt[0], fig_pt[1], x, y, s, "R")


def left_label(fig_pt, y, s, x=LX):
    return lbl(fig_pt[0], fig_pt[1], x, y, s, "L")


def wrap(s, n=17):
    words, lines, cur = s.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def note(fig_pt, x, y, lines, anchor="R"):
    """Leader from fig_pt to (x,y) then stacked lines of text."""
    out = lead(fig_pt[0], fig_pt[1], x, y)
    for i, ln in enumerate(lines):
        out += txt(x, y + i * 13 + 3.5, ln, 10.5, INK,
                   anchor="start" if anchor == "R" else "end", weight="700")
    return out


# ================================================================ 1. CURL
def curl():
    p1, A1 = front(elbows=((SHL + 2, 178), (SHR - 2, 178)),
                   wrists=((SHL + 6, 252), (SHR - 6, 252)),
                   db_ang=(-90, -90), show_muscles=("bicepR",))
    s1 = p1 + ground()
    s1 += right_label((A1["wrR"][0] + 14, 258), 268, "Full hang, palm forward")
    s1 += hint(442, "Stand tall, one arm at a time, elbow glued to your side")
    p2, A2 = front(elbows=((SHL + 4, 182), (SHR - 2, 180)),
                   wrists=((SHL + 8, 254), (SHR + 12, 150)),
                   db_ang=(0, 0), show_muscles=("bicepR",))
    s2 = p2 + ground()
    s2 += arc_pivot((SHR - 3, 184), 40, -168, -74, ORANGE, 2.6)
    s2 += note((SHR - 6, 146), LX, 158, ["Curl until your", "palm is level", "with the shoulder"], "L")
    s2 += note((SHL + 14, 196), LX, 214, ["Elbow stays at", "your ribs"], "L")
    s2 += hint(442, "Squeeze the bicep at the top for one second")
    return two_panel(s1, s2, "A · Start", "B · Top", "arm hanging", "squeezed")


# ================================================================ 2. HAMMER
def hammer():
    p1, A1 = front(elbows=((SHL + 2, 178), (SHR - 2, 178)),
                   wrists=((SHL + 6, 250), (SHR - 6, 250)),
                   db_ang=(90, 90), show_muscles=("bicepR", "foreR"))
    s1 = p1 + ground()
    s1 += right_label((A1["wrR"][0] + 16, 252), 266, "Thumb up (hammer grip)")
    s1 += hint(442, "Knuckles forward, elbow tucked in")
    p2, A2 = front(elbows=((SHL + 3, 180), (SHR - 3, 178)),
                   wrists=((SHL + 20, 148), (SHR - 16, 146)),
                   db_ang=(90, 90), show_muscles=("bicepR",))
    s2 = p2 + ground()
    s2 += arc_pivot((SHR - 3, 184), 40, -168, -76, ORANGE, 2.6)
    s2 += right_label((SHR - 4, 144), 146, "Forearm up to chest")
    s2 += hint(442, "Grip builds the brachialis - pushes the bicep up")
    return two_panel(s1, s2, "A · Start", "B · Up", "hammer grip", "forearm up")


# =============================================================== 3. SIDE RAISE
def lateral_raise():
    p1, A1 = front(elbows=((SHL + 2, 176), (SHR - 2, 176)),
                   wrists=((SHL + 4, 246), (SHR - 4, 246)),
                   db_ang=(0, 0), show_muscles=("deltR",))
    s1 = p1 + ground()
    s1 += note((A1["wrR"][0] + 16, 250), RX, 268, ["Slight bend in", "the elbow"])
    s1 += hint(442, "Dumbbell in front of your thigh, chest up")
    els = ((SHL - 24, 108), (SHR + 24, 108))
    wrs = ((SHL - 68, 102), (SHR + 68, 102))
    p2, A2 = front(elbows=els, wrists=wrs, db_ang=(0, 0),
                   show_muscles=("deltL", "deltR"))
    s2 = p2 + ground()
    s2 += guide_line(SHL - 92, SH_Y + 2, SHR + 92, SH_Y + 2, "#94A3B8", "6 6", 1.2)
    s2 += curve_arrow((SHL - 28, 198), (wrs[0][0] + 8, 128), (4, 40), BLUE, 2.6)
    s2 += note((wrs[1][0] + 4, 116), RX, 140, ["Stop at shoulder", "level"])
    s2 += hint(442, "Lead with the elbow, little finger higher")
    return two_panel(s1, s2, "A · Start", "B · Top", "arms down", "T position")


# =============================================================== 4. OVERHEAD PRESS
def ohp():
    p1, A1 = front(elbows=((SHL - 8, 152), (SHR + 8, 152)),
                   wrists=((SHL + 14, 120), (SHR - 14, 120)),
                   db_ang=(90, 90), show_muscles=("deltR",))
    s1 = p1 + ground()
    s1 += right_label((SHR - 8, 122), 118, "Hand at ear height")
    s1 += right_label((SHR + 10, 158), 166, "Elbow under the wrist")
    s1 += hint(442, "Palm forward, dumbbell at shoulder level")
    p2, A2 = front(elbows=((SHL - 14, 104), (SHR + 14, 104)),
                   wrists=((SHL + 2, 58), (SHR - 2, 58)),
                   db_ang=(0, 0), show_muscles=("deltR", "triR"))
    s2 = p2 + ground()
    s2 += note((SHR + 6, 58), RX, 74, ["Lock out", "overhead"])
    s2 += note((SHL + 2, 214), LX, 224, ["Brace abs,", "squeeze glutes"], "L")
    s2 += hint(442, "Press straight up, do not arch your lower back")
    return two_panel(s1, s2, "A · Rack", "B · Lockout", "at ear", "overhead")


# =============================================================== 5. FRONT RAISE
def front_raise():
    p1, A1 = front(elbows=((SHL + 2, 176), (SHR - 2, 176)),
                   wrists=((SHL + 3, 246), (SHR - 3, 246)),
                   db_ang=(0, 0), show_muscles=("deltR",))
    s1 = p1 + ground()
    s1 += note((A1["wrL"][0] - 14, 250), LX, 268, ["In front of", "your thigh"], "L")
    s1 += hint(442, "Arms hang in front of the thighs, thumbs up")
    p2, A2 = front(elbows=((SHL + 6, 108), (SHR - 6, 108)),
                   wrists=((SHL + 8, 70), (SHR - 8, 70)),
                   db_ang=(0, 0), show_muscles=("deltL", "deltR"))
    s2 = p2 + ground()
    s2 += curve_arrow((SHL + 10, 236), (SHL + 12, 120), (-16, 46), BLUE, 2.6)
    s2 += right_label((SHR - 8, 72), 70, "Stop at eye level")
    s2 += left_label((SHL + 12, 176), 196, "Ribs down, no lean-back")
    s2 += hint(442, "Keep the arm almost straight, lower slowly")
    return two_panel(s1, s2, "A · Start", "B · Top", "thigh level", "eye level")


# ================================================================ 6. KICKBACK
def kickback():
    # side view: torso hinged forward, upper arm held back, forearm travels
    def fig(elbow, wrist, db_ang):
        p, A = hinge(shoulder=(104, 176), elbow=elbow, wrist=wrist, db_ang=db_ang,
                     hip=(206, 230), knee=(190, 320), foot=(172, 410),
                     head_off=(-24, -2), head_tilt=28)
        return p, A
    p1, A1 = fig((152, 190), (150, 250), 90)
    s1 = p1 + ground()
    s1 += guide_line(96, 150, 250, 214, "#CBD5E1", "4 5", 1.2)
    s1 += note((A1["elbow"][0] + 10, A1["elbow"][1]), RX, 172,
               ["Upper arm level", "with the back"])
    s1 += note((A1["wrist"][0] - 4, A1["wrist"][1] + 6), LX, 300, ["Elbow bent", "90 degrees"], "L")
    s1 += hint(442, "Hinge 45 degrees, back flat, elbow pulled up behind you")
    p2, A2 = fig((152, 190), (204, 208), 90)
    s2 = p2 + ground()
    s2 += arc_pivot((154, 192), 56, 84, 6, ORANGE, 2.6)
    s2 += note((A2["wrist"][0] + 8, A2["wrist"][1]), RX, 150,
               ["Straighten the", "arm back"])
    s2 += note((A2["shoulder"][0] + 20, A2["shoulder"][1] + 4), LX, 130,
               ["Upper arm does", "not move"], "L")
    s2 += hint(442, "Squeeze the tricep at the top - only the forearm travels")
    return two_panel(s1, s2, "A · Bent", "B · Extended", "90 degrees", "arm straight")


# ================================================================ 7. OVERHEAD EXTENSION
def overhead_extension():
    S = 0.84
    # A: elbows up, dumbbell behind the head
    p1, A1 = front(elbows=((CX - 20, 62), (CX + 20, 62)),
                   wrists=((CX - 12, 120), (CX + 12, 120)),
                   show_db=(False, False), show_muscles=("triR",))
    s1 = fit(p1, S) + fit(dumbbell((CX, 118), 0, plates=3, bar_half=25), S) + ground()
    s1 += note((CX + 26, 118), RX, 132, ["Elbow points up,", "close to the head"])
    s1 += note((CX - 14, 124), LX, 96, ["Dumbbell drops", "behind the head"], "L")
    s1 += hint(442, "Both hands on one dumbbell, elbows up by your ears")
    # B: forearms straighten
    p2, A2 = front(elbows=((CX - 20, 62), (CX + 20, 62)),
                   wrists=((CX - 12, -6), (CX + 12, -6)),
                   show_db=(False, False), show_muscles=("triR",))
    s2 = fit(p2, S) + ground() + fit(dumbbell((CX, -6), 0, plates=3, bar_half=25), S)
    s2 += note((CX + 30, 58), RX, 96, ["Straighten the", "arms overhead"])
    s2 += note((CX - 24, 150), LX, 156, ["Ribs down,", "no arch"], "L")
    s2 += hint(442, "Only the forearms move - elbows stay pointing up")
    return two_panel(s1, s2, "A · Bent", "B · Straight", "behind head", "locked out")


# ================================================================ 8. SEATED EXTENSION
def seated_extension():
    def fig(wrist, hand_ang):
        return seated(shoulder=(150, 196), elbow=(152, 262), wrist=wrist,
                      hand_ang=hand_ang, db_ang=-90, plates=3, lean=24, seat_y=292)
    p1, A1 = fig((156, 322), 0)
    s1 = p1 + ground()
    s1 += lead(168, 244, 258, 232)
    s1 += Rt(236, "Elbow braced on thigh")
    s1 += lead(A1["wrist"][0] - 4, A1["wrist"][1], 258, 330)
    s1 += Rt(334, "Forearm hangs down")
    s1 += lead(112, 226, 92, 200) + L(204, "Lean forward,")
    s1 += L(218, "back flat")
    s1 += hint(442, "Lean forward and brace the back of your arm on your thigh")
    p2, A2 = fig((176, 218), -30)
    s2 = p2 + ground()
    s2 += arc_pivot((153, 264), 56, 84, 8, ORANGE, 2.6)
    s2 += lead(A2["wrist"][0] + 10, A2["wrist"][1], 258, 208)
    s2 += Rt(212, "Curl to the shoulder")
    s2 += lead(170, 250, 258, 268)
    s2 += Rt(272, "Upper arm stays put")
    s2 += hint(442, "No swinging: the thigh anchors your arm")
    return two_panel(s1, s2, "A · Down", "B · Up", "arm supported", "curled")


# ================================================================ 9. CONCENTRATION CURL
def concentration_curl():
    def fig(wrist, hand_ang):
        return seated(shoulder=(150, 196), elbow=(151, 268), wrist=wrist,
                      hand_ang=hand_ang, db_ang=-90, plates=3, lean=26, seat_y=292)
    p1, A1 = fig((158, 334), 0)
    s1 = p1 + ground()
    s1 += lead(168, 250, 258, 240)
    s1 += Rt(244, "Elbow on inner thigh")
    s1 += lead(A1["wrist"][0] - 4, A1["wrist"][1], 258, 338)
    s1 += Rt(342, "Start: arm long")
    s1 += hint(442, "Knees apart, elbow braced on the inner thigh")
    p2, A2 = fig((180, 224), -34)
    s2 = p2 + ground()
    s2 += arc_pivot((152, 270), 62, 86, 10, ORANGE, 2.6)
    s2 += lead(A2["wrist"][0] + 10, A2["wrist"][1], 258, 214)
    s2 += Rt(218, "Curl to the shoulder")
    s2 += lead(A2["wrist"][0] + 8, A2["wrist"][1] + 16, 258, 258)
    s2 += Rt(262, "Hold, then lower slow")
    s2 += hint(442, "Best single-dumbbell bicep builder - hold the top 2 s")
    return two_panel(s1, s2, "A · Start", "B · Top", "arm long", "peak squeeze")


# =============================================================== 10. BENT-OVER ROW
def bent_over_row():
    p1, A1 = hinge()
    s1 = shift(p1, -24) + ground()
    s1 += note((70, 146), 238, 140, ["Back flat, eyes down"])
    s1 += note((A1["wrist"][0] + 18, A1["wrist"][1] + 6), 238, 300, ["Arm long,", "dumbbell below"])
    s1 += note((A1["knee"][0] + 30, A1["knee"][1] + 6), 238, 348, ["Soft knees,", "hips back"])
    s1 += hint(442, "Hinge at the hips until your chest is over your toes")
    p2, A2 = hinge(elbow=(132, 196), wrist=(150, 240), db_ang=-90)
    s2 = shift(p2, -24) + ground()
    s2 += arc_pivot((109, 199), 46, -66, 14, ORANGE, 2.6)
    s2 += note((A2["wrist"][0] - 10, A2["wrist"][1]), 238, 232, ["Dumbbell to", "the ribs"])
    s2 += note((A2["shoulder"][0] + 40, A2["shoulder"][1] + 16), 238, 160,
               ["Squeeze the", "shoulder blade"])
    s2 += hint(442, "Pull with the elbow, lower slowly, no swinging")
    return two_panel(s1, s2, "A · Hang", "B · Row", "arm long", "elbow high")


ALL = [
    ("curl", curl),
    ("hammer", hammer),
    ("lateral", lateral_raise),
    ("ohp", ohp),
    ("frontraise", front_raise),
    ("kickback", kickback),
    ("oh_ext", overhead_extension),
    ("seated_ext", seated_extension),
    ("conc_curl", concentration_curl),
    ("row", bent_over_row),
]
