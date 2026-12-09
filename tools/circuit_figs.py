"""The 7 circuit exercises for the 3-round dumbbell circuit (start/finish pairs)."""
import math
from figure_lib import (fit, shift, two_panel, ground, txt, leader, curve_arrow, arc_pivot,
                        rotation_arc, guide_line, dumbbell, WHITE, BLUE, ORANGE,
                        MUTED, INK, ORANGE_D, muscle)
from bases import front, side, seated, hinge
from bases2 import bench_support, lying_floor, three_quarter

CX = 180.0
SHL, SHR = CX - 42, CX + 42
LX, RX = 104, 250


# ------------------------------------------------------------------ labels
def lead(x1, y1, x2, y2):
    return leader(x1, y1, x2, y2, "#A8B8CB")


# When COMPACT is True the figures are drawn without callout text - used by the
# popup, where a 736px-wide drawing is scaled down to ~374px and the callouts
# would be unreadable. The guide page uses the fully annotated version.
COMPACT = False


def note(fig_pt, x, y, lines, anchor="R"):
    if COMPACT:
        return ""
    out = lead(fig_pt[0], fig_pt[1], x, y)
    for i, ln in enumerate(lines):
        out += txt(x, y + i * 13 + 3.5, ln, 10.5, INK,
                   anchor="start" if anchor == "R" else "end", weight="700")
    return out


def hint(y, s):
    if COMPACT:
        return ""
    return txt(180, y, s, 10, MUTED, anchor="middle", weight="700")


# ========================================================= 1. ARNOLD PRESS
def arnold_press():
    p1, A1 = front(elbows=((SHL + 10, 164), (SHR - 10, 164)),
                   wrists=((SHL + 22, 136), (SHR - 22, 136)),
                   db_ang=(90, 90), hands_ang=(-20, 20), show_muscles=("deltR",),
                   db_scale=0.9)
    s1 = p1 + ground()
    s1 += note((SHR - 26, 134), LX, 116, ["Palm faces your", "chest"], "L")
    s1 += hint(442, "Start with the dumbbell at your shoulder, palm facing you")
    p2, A2 = front(elbows=((SHL - 14, 102), (SHR + 14, 102)),
                   wrists=((SHL - 4, 40), (SHR + 4, 40)),
                   db_ang=(0, 0), show_muscles=("deltR", "triR"))
    s2 = p2 + ground()
    s2 += arc_pivot((SHR + 12, 150), 46, -170, -60, ORANGE, 2.5)
    s2 += note((SHR + 8, 44), RX, 74, ["Press up, rotate", "the palm forward"])
    s2 += hint(442, "Finish locked out overhead with the palm facing forward")
    return two_panel(s1, s2, "Start", "Finish", "at the shoulder", "locked out")


# ====================================================== 2. LATERAL RAISE
def lateral_raise():
    p1, A1 = front(elbows=((SHL + 2, 176), (SHR - 2, 176)),
                   wrists=((SHL + 4, 246), (SHR - 4, 246)),
                   db_ang=(0, 0), show_muscles=("deltR",))
    s1 = p1 + ground()
    s1 += note((A1["wrR"][0] + 12, 248), RX, 268, ["Slight bend in the elbow"])
    s1 += hint(442, "Dumbbell beside your thigh, chest up, ribs down")
    els = ((SHL - 24, 108), (SHR + 24, 108))
    wrs = ((SHL - 68, 102), (SHR + 68, 102))
    p2, A2 = front(elbows=els, wrists=wrs, db_ang=(0, 0),
                   show_muscles=("deltL", "deltR"))
    s2 = p2 + ground()
    s2 += guide_line(SHL - 92, 110, SHR + 92, 110, "#94A3B8", "6 6", 1.2)
    s2 += curve_arrow((SHL - 26, 200), (wrs[0][0] + 8, 126), (4, 40), BLUE, 2.5)
    s2 += note((wrs[1][0] + 2, 116), RX, 140, ["Out to the side,", "stop at shoulder", "line"])
    s2 += hint(442, "Lead with the elbow, no swinging, lower for 3 seconds")
    return two_panel(s1, s2, "Start", "Finish", "arms down", "at shoulder level")


# ================================================ 3. OVERHEAD TRICEP EXT
def overhead_triceps():
    """3/4 view so the working elbow reads clearly beside the head."""
    S = 0.86
    sh = (134, 104)

    p1, A1 = three_quarter(elbows=((134, 52), (218, 178)),
                           wrists=((172, 74), (222, 246)),
                           db_ang=(0, -90), show_db=(True, False), db_scale=0.95)
    s1 = fit(p1, S) + ground()
    s1 += note((172, 80), RX, 150, ["Elbow up, hand", "behind the head"])
    s1 += hint(442, "Upper arm vertical beside your ear, elbow bent")
    p2, A2 = three_quarter(elbows=((134, 52), (218, 178)),
                           wrists=((130, -12), (222, 246)),
                           db_ang=(0, -90), show_db=(True, False), db_scale=0.95)
    s2 = fit(p2, S) + ground()
    s2 += note((134, 34), LX, 84, ["Straighten the", "arm up"], "L")
    s2 += note((160, 130), RX, 190, ["Elbow stays", "by the ear"])
    s2 += hint(442, "Only the forearm moves - the upper arm never leaves your ear")
    return two_panel(s1, s2, "Start", "Finish", "behind head", "locked out")


# ================================================= 4. CONCENTRATION CURL
def concentration_curl():
    def fig(wrist, hand_ang):
        return seated(shoulder=(150, 196), elbow=(151, 268), wrist=wrist,
                      hand_ang=hand_ang, db_ang=-90, plates=3, lean=26, seat_y=292)
    p1, A1 = fig((158, 334), 0)
    s1 = p1 + ground()
    s1 += note((168, 250), RX, 238, ["Elbow braced on", "the inner thigh"])
    s1 += note((A1["wrist"][0] - 6, 336), RX, 330, ["Arm hangs", "straight down"])
    s1 += hint(442, "Sit, knees apart, elbow pressed into the inside of the thigh")
    p2, A2 = fig((180, 224), -34)
    s2 = p2 + ground()
    s2 += arc_pivot((152, 270), 62, 86, 10, ORANGE, 2.5)
    s2 += note((A2["wrist"][0] + 12, 220), RX, 206, ["Squeeze the", "bicep at the top"])
    s2 += hint(442, "One arm at a time, 3 seconds down, no torso swing")
    return two_panel(s1, s2, "Start", "Finish", "arm long", "peak squeeze")


# ================================================= 5. REAR DELT FLY
def rear_delt_fly():
    def fig(elbow, wrist, db_ang):
        return hinge(shoulder=(104, 172), elbow=elbow, wrist=wrist, db_ang=db_ang,
                     hip=(200, 232), knee=(186, 318), foot=(172, 410),
                     head_off=(-24, -2), head_tilt=28, plates=3)
    p1, A1 = fig((116, 232), (120, 292), -90)
    s1 = p1 + ground()
    s1 += note((70, 146), 236, 132, ["Back flat, hinge", "at the hips"])
    s1 += note((A1["wrist"][0] + 12, A1["wrist"][1] + 6), 236, 300,
               ["Arm long, weight", "under the chest"])
    s1 += hint(442, "Hinge until your chest is over your toes, soft knees")
    p2, A2 = fig((150, 210), (202, 176), 0)
    s2 = p2 + ground()
    s2 += arc_pivot((118, 214), 92, 66, -26, ORANGE, 2.5)
    s2 += note((A2["wrist"][0] + 6, A2["wrist"][1]), 236, 168,
               ["Sweep out to", "shoulder height"])
    s2 += note((A2["shoulder"][0] + 26, A2["shoulder"][1] + 6), 236, 116,
               ["Squeeze the", "rear delt"])
    s2 += hint(442, "Little-finger leads, stop at shoulder height, lower slowly")
    return two_panel(s1, s2, "Start", "Finish", "arm hanging", "wide arc")


# ================================================== 6. TRICEP KICKBACK
def tricep_kickback():
    p1, A1 = bench_support(elbow=(170, 182), wrist=(170, 238), db_ang=-90)
    s1 = p1 + ground()
    s1 += note((A1["elbow"][0] + 10, A1["elbow"][1]), RX, 168,
               ["Upper arm level", "with the back"])
    s1 += note((A1["wrist"][0] - 6, A1["wrist"][1] + 4), LX, 300,
               ["Elbow at 90", "degrees"], "L")
    s1 += hint(442, "Brace the far hand on a bench, back flat, elbow pulled up")
    p2, A2 = bench_support(elbow=(170, 182), wrist=(228, 176), db_ang=-90)
    s2 = p2 + ground()
    s2 += arc_pivot((172, 184), 56, 84, -70, ORANGE, 2.5)
    s2 += note((A2["wrist"][0] + 8, A2["wrist"][1]), RX, 146,
               ["Straighten the", "arm back"])
    s2 += note((A2["shoulder"][0] + 18, A2["shoulder"][1] + 2), LX, 126,
               ["Upper arm does", "not move"], "L")
    s2 += hint(442, "Squeeze the tricep at the top, only the forearm travels")
    return two_panel(s1, s2, "Start", "Finish", "90 degrees", "arm straight")


# ================================================ 7. FLOOR CHEST FLY
def floor_fly():
    p1, A1 = lying_floor(arm=((176, 292), (176, 248)),
                         far_arm=((160, 300), (160, 256)), db_ang=0)
    s1 = shift(p1, 34) + ground()
    s1 += note((210, 244), LX, 150, ["Arms straight up", "over the chest"], "L")
    s1 += note((120, 306), LX, 214, ["Head and back", "flat on the floor"], "L")
    s1 += hint(442, "Knees bent, one dumbbell pressed over your chest")
    p2, A2 = lying_floor(arm=((214, 352), (250, 374)),
                         far_arm=((118, 362), (80, 376)), db_ang=0)
    s2 = shift(p2, 34) + ground()
    s2 += arc_pivot((178, 346), 54, -20, 18, ORANGE, 2.5)
    s2 += note((150, 288), LX, 236, ["Open wide until", "the arm touches", "the floor"], "L")
    s2 += hint(442, "Floor fly: chest work that spares the triceps")
    return two_panel(s1, s2, "Start", "Finish", "over chest", "arms wide")


_two_panel = two_panel


def two_panel(left, right, cap_l="Start", cap_r="Finish", badge_l=None,
              badge_r=None, note_l="", note_r=""):
    if COMPACT:
        # trim the empty margins (and skip the badges) so the drawing fills the
        # small popup card
        return _two_panel(left, right, cap_l, cap_r, None, None, "", "",
                          crop=(70, 6, 596, 424))
    return _two_panel(left, right, cap_l, cap_r, badge_l, badge_r, note_l, note_r)


ALL = [
    ("arnold", arnold_press),
    ("lateral", lateral_raise),
    ("oh_ext", overhead_triceps),
    ("conc", concentration_curl),
    ("rear_fly", rear_delt_fly),
    ("kickback", tricep_kickback),
    ("floor_fly", floor_fly),
]
