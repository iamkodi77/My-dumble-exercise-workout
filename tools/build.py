"""Assemble the illustrated workout guide (single self-contained HTML file)."""
import sys, os, math, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exercises as E
from figure_lib import (W, H, two_panel, ground, txt, chip, dumbbell, body, capsule,
                        blob, head, ORANGE, BLUE, WHITE, DARK, MID, INK, MUTED, smooth,
                        STEEL, leader, curve_arrow)

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "arm-builder.html")


# ---------------------------------------------------------------- data
EX = [
    dict(id="curl", n=1, name="Standing One-Arm Curl", fig=E.curl,
         target="Biceps", tag="Biceps - main mass", role="Main lift",
         sets="4 sets x 8-12 reps each arm", rest="75 s",
         why="The bread-and-butter bicep builder. With a single dumbbell you do all "
             "the reps on your weaker arm first, then match that number with the "
             "stronger arm - so both arms grow evenly.",
         cues=["Stand tall, feet hip-width, ribs down.",
               "Elbow pinned to your side - it does not drift forward.",
               "Curl up in 2 seconds, squeeze 1 second, lower in 3 seconds.",
               "Stop 1 rep before your form breaks."],
         mistakes=["Swinging the torso to throw the weight up.",
                   "Letting the elbow travel forward at the top.",
                   "Dropping the weight fast on the way down (that is where the growth is)."]),
    dict(id="hammer", n=2, name="Hammer Curl", fig=E.hammer,
         target="Brachialis + biceps", tag="Biceps thickness", role="Mass",
         sets="3 sets x 10-12 reps each arm", rest="60 s",
         why="A neutral (thumb-up) grip shifts work onto the brachialis, a muscle that "
             "sits under the bicep. Grow it and your whole upper arm looks thicker and wider.",
         cues=["Palm faces your body, thumb on top.",
               "Elbow stays glued to the ribs.",
               "Curl straight up to chest height, no twisting.",
               "Feel the outer edge of your arm working."],
         mistakes=["Rotating the wrist (that turns it into a normal curl).",
                   "Leaning back to help the dumbbell up."]),
    dict(id="lateral", n=3, name="Single-Arm Lateral Raise", fig=E.lateral_raise,
         target="Side deltoid", tag="Shoulder width", role="Width",
         sets="3 sets x 12-15 reps each arm", rest="45 s",
         why="This is the exercise that builds shoulder WIDTH. Side delts respond to "
             "moderate weight and higher reps, so keep it strict and light-ish.",
         cues=["Stand tall, tiny bend in the elbow.",
               "Lead with the elbow, raise out to the side.",
               "Stop at shoulder height - not higher.",
               "Lower for 3 seconds, do not let it drop."],
         mistakes=["Shrugging the shoulder up into your ear.",
                   "Swinging the body to start the rep.",
                   "Going too heavy - the delt is small."]),
    dict(id="ohp", n=4, name="Single-Arm Overhead Press", fig=E.ohp,
         target="Front + side deltoid, triceps", tag="Shoulder mass", role="Overhead strength",
         sets="3 sets x 8-10 reps each arm", rest="75 s",
         why="The main mass-builder for the shoulders, and it hits the triceps hard too. "
             "One arm at a time also works your core, which keeps the ribcage honest.",
         cues=["Start with the dumbbell at ear height, palm forward.",
               "Brace your abs and squeeze your glutes.",
               "Press straight up until the arm locks out.",
               "Lower under control to ear height."],
         mistakes=["Arching the lower back to press the weight.",
                   "Pressing out in front instead of straight up.",
                   "Half reps - go all the way up and all the way down."]),
    dict(id="frontraise", n=5, name="Front Raise", fig=E.front_raise,
         target="Front deltoid", tag="Shoulder front", role="Finisher",
         sets="2 sets x 12-15 reps each arm", rest="45 s",
         why="Targets the front of the shoulder and adds the 'cap' look from the front. "
             "The front delt also gets work from pressing, so this stays light.",
         cues=["Dumbbell resting in front of the thigh.",
               "Arm almost straight, thumbs up.",
               "Raise forward to eye level only.",
               "Lower slowly - no swinging."],
         mistakes=["Leaning back as the weight rises.",
                   "Using momentum from the hips.",
                   "Raising above eye level (shifts work to the traps)."]),
    dict(id="kickback", n=6, name="Triceps Kickback", fig=E.kickback,
         target="Triceps (all 3 heads)", tag="Triceps", role="Shape + tone",
         sets="3 sets x 12-15 reps each arm", rest="45 s",
         why="Isolates the triceps with the arm locked at your side. Two-thirds of your "
             "upper-arm size is triceps, so this is not optional if you want bulky arms.",
         cues=["Hinge forward about 45 degrees, back flat.",
               "Upper arm tight against your ribs, elbow bent 90 degrees.",
               "Straighten the arm straight back until it locks.",
               "Squeeze for 1 second, return slowly."],
         mistakes=["Lifting the whole upper arm (that turns it into a row).",
                   "Rounding the back.",
                   "Rushing - the range of motion is short, so control is everything."]),
    dict(id="oh_ext", n=7, name="Overhead Triceps Extension", fig=E.overhead_extension,
         target="Triceps (long head)", tag="Triceps stretch", role="Mass",
         sets="3 sets x 10-12 reps", rest="60 s",
         why="The stretched overhead position hits the long head of the triceps, which is "
             "the part that gives the arm its thickness from behind. Both hands share one "
             "dumbbell, so it works well with your single dumbbell.",
         cues=["Hold one dumbbell with both hands.",
               "Elbows point up, close to your head.",
               "Lower behind the head until you feel a stretch.",
               "Straighten the arms - elbows do not flare out."],
         mistakes=["Letting the elbows drift wide.",
                   "Flaring the ribs / arching the back.",
                   "Using the lower back to throw the weight up."]),
    dict(id="seated_ext", n=8, name="Seated Arm-Braced Extension", fig=E.seated_extension,
         target="Biceps (strict)", tag="Biceps - strict", role="Strict isolation",
         sets="3 sets x 12-15 reps each arm", rest="45 s",
         why="The back of your upper arm is braced on your thigh, so the bicep has to do "
             "100% of the work with zero cheating. Ideal when your dumbbell is light.",
         cues=["Sit, feet flat, lean forward slightly.",
               "Rest the back of your upper arm on the inside of your thigh.",
               "Curl the dumbbell up to your shoulder.",
               "Squeeze, then lower all the way down."],
         mistakes=["Lifting the elbow off the thigh.",
                   "Rocking the torso to help.",
                   "Short, bouncy reps."]),
    dict(id="conc_curl", n=9, name="Concentration Curl", fig=E.concentration_curl,
         target="Biceps (peak)", tag="Biceps peak", role="Peak builder",
         sets="3 sets x 10-12 reps each arm", rest="60 s",
         why="The most isolated bicep exercise there is. The braced elbow means every bit "
             "of tension goes into the bicep, which builds the peak.",
         cues=["Sit, knees wide, elbow on the inner thigh.",
               "Let the arm hang straight down.",
               "Curl up toward the opposite shoulder.",
               "Hold the top for 2 seconds, lower for 3."],
         mistakes=["Pulling with the shoulder.",
                   "Not going all the way down at the bottom.",
                   "Standing up mid-set."]),
    dict(id="row", n=10, name="Bent-Over Row", fig=E.bent_over_row,
         target="Rear deltoid + biceps + back", tag="Rear delts", role="Balance",
         sets="3 sets x 10-12 reps each arm", rest="60 s",
         why="Rear delts are what make shoulders look round from the side and stop them "
             "looking hunched. This also loads the biceps and upper back, so your whole "
             "arm-shoulder frame grows together.",
         cues=["Feet hip-width, hinge at the hips, back flat.",
               "Arm hangs long, dumbbell below your chest.",
               "Pull the elbow up past your ribs.",
               "Squeeze the shoulder blade, lower slowly."],
         mistakes=["Rounding the back.",
                   "Standing up as you pull.",
                   "Yanking with the lower back instead of the arm."]),
]

WARMUP = [
    ("Arm circles", "30 s forward + 30 s backward, small to large"),
    ("Shoulder rolls", "15 each direction, slow"),
    ("Elbow open-close", "10 reps, arms out to the sides"),
    ("Hinge + reach", "8 slow reps, hands on hips then reach down"),
    ("Empty-hand curls", "15 reps each arm - feel the bicep switch on"),
]


# ---------------------------------------------------------------- hero figure
def hero_svg():
    """Front view 'bulky arm' hero illustration with the muscle map."""
    p = []
    c = 150.0
    # legs
    for hp, kn, an in [((c - 16, 226), (c - 18, 318), (c - 22, 392)),
                       ((c + 16, 226), (c + 18, 318), (c + 22, 392))]:
        p.append(capsule(hp, kn, 32, DARK, w2=21))
        p.append(capsule(kn, an, 21, DARK, w2=13))
        p.append('<rect x="%.1f" y="%.1f" width="25" height="16" rx="7.5" fill="%s"/>'
                 % (an[0] - 12.5, 402, DARK))
    tp = [(c - 17, 82), (c - 42, 99), (c - 50, 122), (c - 34, 152),
          (c - 25, 176), (c - 28, 200), (c - 25, 222), (c, 231),
          (c + 25, 222), (c + 28, 200), (c + 25, 176), (c + 34, 152),
          (c + 50, 122), (c + 42, 99), (c + 17, 82)]
    p.append(body(tp, DARK))
    for dy in (0, 5):
        p.append('<path d="M %.1f %.1f q 14 9 28 0" fill="none" stroke="%s" '
                 'stroke-width="2.3" opacity="0.5" stroke-linecap="round"/>'
                 % (c - 14, 122 + dy, MID))
    p.append('<line x1="%.1f" y1="132" x2="%.1f" y2="198" stroke="%s" stroke-width="2" '
             'opacity="0.42"/>' % (c, c, MID))
    for yy in (152, 168, 184):
        p.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.6" '
                 'opacity="0.35"/>' % (c - 13, yy, c + 13, yy, MID))
    p.append(capsule((c, 60), (c, 98), 18, DARK, w2=24))
    p.append(head((c, 46), r=19, face=0))
    # bulky arms
    ARMS = []
    for sgn in (-1, 1):
        sh = (c + sgn * 56, 108)
        el = (c + sgn * 68, 182)
        wr = (c + sgn * 74, 250)
        p.append(capsule(sh, el, 33, DARK, w2=26, halo=5.5))
        p.append(capsule(el, wr, 26, DARK, w2=16, halo=5.5))
        p.append(blob(sh, 20, 21, sgn * 12, DARK, halo=5.5))
        # muscle badges: delt (orange), bicep (orange), forearm (blue)
        p.append('<circle cx="%.1f" cy="%.1f" r="11" fill="%s" stroke="%s" '
                 'stroke-width="2.5"/>' % (sh[0], sh[1] - 3, ORANGE, WHITE))
        mx, my = (sh[0] + el[0]) / 2 + sgn * 3, (sh[1] + el[1]) / 2
        p.append('<ellipse cx="%.1f" cy="%.1f" rx="12" ry="25" transform="rotate(%.1f %.1f %.1f)" '
                 'fill="%s" stroke="%s" stroke-width="2.5" opacity="0.95"/>'
                 % (mx, my, sgn * 6, mx, my, ORANGE, WHITE))
        fx, fy = (el[0] + wr[0]) / 2, (el[1] + wr[1]) / 2
        p.append('<ellipse cx="%.1f" cy="%.1f" rx="9" ry="18" transform="rotate(%.1f %.1f %.1f)" '
                 'fill="%s" opacity="0.95"/>'
                 % (fx, fy, sgn * 5, fx, fy, BLUE))
        ARMS.append(dict(sh=sh, el=el, wr=wr))
    p.append(dumbbell((ARMS[0]["wr"][0], 262), 0, plates=3))
    p.append(dumbbell((ARMS[1]["wr"][0], 262), 0, plates=3))

    def lab(x1, y1, x2, y2, s, anchor="start", color=INK):
        return leader(x1, y1, x2, y2, "#9FB0C4") + txt(x2 + (3 if anchor == "start" else -3),
                                                      y2 + 3.5, s, 10.5, color,
                                                      anchor=anchor, weight="700")
    d = ARMS[1]
    labels = []
    labels.append(lab(d["sh"][0] + 20, d["sh"][1] - 4, 268, 92, "Side deltoid"))
    labels.append(lab(d["el"][0] - 6, 150, 268, 132, "Biceps"))
    labels.append(lab(d["el"][0] + 16, 172, 268, 176, "Triceps"))
    labels.append(lab(d["el"][0] + 8, 216, 268, 220, "Forearm + grip", color="#1D4ED8"))
    e = ARMS[0]
    labels.append(leader(e["sh"][0] - 20, e["sh"][1] - 6, 62, 96, "#9FB0C4"))
    labels.append(txt(60, 94, "Shoulder", 10.5, INK, anchor="end"))
    labels.append(txt(60, 106, "width", 10.5, INK, anchor="end"))
    labels.append(leader(e["el"][0] - 10, 210, 62, 238, "#9FB0C4"))
    labels.append(txt(60, 236, "Grip +", 10.5, INK, anchor="end"))
    labels.append(txt(60, 248, "forearm", 10.5, INK, anchor="end"))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 14 400 428" width="100%" '
           'role="img" aria-label="Muscle map of the arm">'
           + "".join(p) + ground(c, 420, 210) + "".join(labels) + "</svg>")
    return svg


def plate_stack_svg():
    """Dumbbell anatomy + the 5 lb plate maths."""
    parts = []
    # big dumbbell illustration
    parts.append('<g transform="translate(150 92) scale(1.9)">'
                 + dumbbell((0, 0), 0, plates=3, plate_h=24, plate_w=6.6, bar_half=30)
                 + "</g>")
    labels = []
    labels.append(leader(150 - 30 * 1.9 - 8, 92, 20, 44))
    labels.append(txt(18, 40, "5 lb plates", 10.5, INK, anchor="start"))
    labels.append(leader(150 - 4, 92 - 12, 60, 132))
    labels.append(txt(58, 148, "Bar + collars ~2 lb", 10.5, INK, anchor="start"))
    labels.append(leader(150 + 30 * 1.9 + 8, 92, 320, 44))
    labels.append(txt(322, 40, "Spin collar", 10.5, INK, anchor="end"))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 170" width="100%" '
           'style="max-width:420px">'
           '<rect width="340" height="170" rx="14" fill="#F8FAFC"/>'
           + "".join(parts) + "".join(labels) + '</svg>')
    return svg


def load_table_html():
    rows = [
        (2, "10 lb", "Warm-up sets, lateral raises, front raises", "Start here"),
        (4, "20 lb", "Curls, kickbacks, rows", "Main working weight"),
        (5, "25 lb", "Curls, overhead press, row", "Strong phase"),
        (6, "30 lb", "Overhead press, row, hammer curl", "Advanced"),
    ]
    trs = []
    for plates, total, use, note in rows:
        trs.append(
            "<tr><td><b>%d</b> <span class='muted'>plates</span></td>"
            "<td><b>%s</b></td><td>%s</td><td class='muted'>%s</td></tr>"
            % (plates, total, use, note))
    return ("<table class='grid'><thead><tr><th>Each side</th><th>Total</th>"
            "<th>Use it for</th><th>Phase</th></tr></thead><tbody>"
            + "".join(trs) + "</tbody></table>")


def week_svg():
    """Training week: 3 lifting days + walking days."""
    days = [("Mon", "A", "Arms + Shoulders"), ("Tue", "W", "Walk 25 min"),
            ("Wed", "B", "Arms + Push"), ("Thu", "W", "Walk 25 min"),
            ("Fri", "C", "Arms + Pull"), ("Sat", "W", "Walk / rest"),
            ("Sun", "R", "Full rest")]
    col = {"A": "#2563EB", "B": "#2563EB", "C": "#2563EB", "W": "#10B981", "R": "#94A3B8"}
    w = 88
    out = []
    for i, (d, k, label) in enumerate(days):
        x = 12 + i * (w + 8)
        out.append('<rect x="%d" y="10" width="%d" height="86" rx="12" fill="%s" '
                   'opacity="%s"/>' % (x, w, col[k], "0.12" if k in "WR" else "0.10"))
        out.append('<circle cx="%d" cy="34" r="13" fill="%s"/>' % (x + w / 2, col[k]))
        out.append(txt(x + w / 2, 38, k, 12, WHITE, weight="800"))
        out.append(txt(x + w / 2, 62, d, 11.5, INK, weight="800"))
        out.append(txt(x + w / 2, 80, label.split(" ")[0], 9.5, MUTED, weight="600"))
        if len(label.split(" ")) > 1:
            out.append(txt(x + w / 2, 91, " ".join(label.split(" ")[1:]), 9.5, MUTED,
                           weight="600"))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 108" width="100%" '
            'role="img">' + "".join(out) + '</svg>')


def muscle_map_svg():
    """Which muscle each exercise hits - simple bar meter."""
    items = [("Biceps", 85, "#F97316"), ("Triceps", 75, "#2563EB"),
             ("Side delts", 78, "#0EA5E9"), ("Front delts", 60, "#22C55E"),
             ("Rear delts", 52, "#A855F7"), ("Forearms", 46, "#EF4444")]
    out = []
    for i, (name, val, col) in enumerate(items):
        y = 26 + i * 40
        out.append(txt(118, y + 4, name, 11.5, INK, anchor="end", weight="700"))
        out.append('<rect x="128" y="%d" width="330" height="12" rx="6" fill="#EDF2F8"/>' % (y - 6))
        out.append('<rect x="128" y="%d" width="%.1f" height="12" rx="6" fill="%s"/>'
                   % (y - 6, 330 * val / 100.0, col))
        out.append(txt(470, y + 4, "%d%%" % val, 10.5, MUTED, anchor="start", weight="700"))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 280" width="100%" '
            'role="img">' + "".join(out) + '</svg>')


def donut(value, label, sub, color="#2563EB"):
    r = 38
    circ = 2 * math.pi * r
    dash = circ * value / 100.0
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="100%%">'
            '<circle cx="55" cy="55" r="%d" fill="none" stroke="#EDF2F8" stroke-width="12"/>'
            '<circle cx="55" cy="55" r="%d" fill="none" stroke="%s" stroke-width="12" '
            'stroke-linecap="round" stroke-dasharray="%.1f %.1f" '
            'transform="rotate(-90 55 55)"/>'
            '%s%s</svg>'
            % (r, r, color, dash, circ, txt(55, 52, label, 17, INK, weight="800"),
               txt(55, 68, sub, 8.5, MUTED, weight="700")))


# ---------------------------------------------------------------- page
def exercise_block(i, ex, fig_svg):
    mistakes = "".join("<li>%s</li>" % m for m in ex["mistakes"])
    cues = "".join("<li>%s</li>" % c for c in ex["cues"])
    return """
  <article class="ex" id="ex-{id}">
    <header class="ex-head">
      <div class="ex-num">{n:02d}</div>
      <div>
        <h3>{name}</h3>
        <p class="ex-sub"><span class="pill">{target}</span> <span class="pill ghost">{role}</span></p>
      </div>
      <div class="ex-sets">
        <div><b>{sets}</b><span>volume</span></div>
        <div><b>{rest}</b><span>rest</span></div>
      </div>
    </header>
    <div class="ex-fig">{fig}</div>
    <div class="ex-body">
      <div class="ex-why">
        <h4>Why it works</h4>
        <p>{why}</p>
        <h4>Your four cues</h4>
        <ol class="cues">{cues}</ol>
      </div>
      <div class="ex-side">
        <h4>Common mistakes</h4>
        <ul class="mistakes">{mistakes}</ul>
      </div>
    </div>
  </article>""".format(id=ex["id"], n=ex["n"], name=ex["name"], target=ex["target"],
                        role=ex["role"], sets=ex["sets"], rest=ex["rest"],
                        fig=fig_svg, why=ex["why"], cues=cues, mistakes=mistakes)


def build():
    figs = {k: f() for k, f in E.ALL}
    figures_html = "\n".join(exercise_block(i, ex, figs[ex["id"]])
                             for i, ex in enumerate(EX))

    warm = "".join(
        "<li><b>%s</b><span>%s</span></li>" % (a, b) for a, b in WARMUP)

    a = ["curl", "hammer", "ohp", "lateral", "row"]
    b = ["curl", "oh_ext", "lateral", "kickback", "conc_curl"]
    c = ["hammer", "ohp", "row", "frontraise", "seated_ext"]

    def session(name, subtitle, ids, rpe):
        rows = []
        for k in ids:
            ex = next(e for e in EX if e["id"] == k)
            rows.append("<tr><td class='ses-name'>%s</td><td>%s</td><td class='muted'>%s</td></tr>"
                        % (ex["name"], ex["sets"], ex["rest"]))
        return """
      <div class="session">
        <div class="session-head"><h4>%s</h4><span>%s</span></div>
        <table class="sestable"><tbody>%s</tbody></table>
        <p class="session-note">%s</p>
      </div>""" % (name, subtitle, "".join(rows), rpe)

    today = datetime.date.today().isoformat()

    html = TEMPLATE.format(
        hero=hero_svg(),
        week=week_svg(),
        donut_w=donut(85, "80", "1-2 reps left", "#2563EB"),
        donut_r=donut(62, "60s", "between sets", "#F97316"),
        musclemap=muscle_map_svg(),
        plates=plate_stack_svg(),
        loadtable=load_table_html(),
        warm="".join("<li><b>%s</b> - %s</li>" % (x, y) for x, y in WARMUP),
        exercises=figures_html,
        sessionA=session("Day A - Heavy", "Biceps focus + press", a,
                         "Leave 1-2 reps in the tank on every set. If you cannot control the lowering, drop a plate."),
        sessionB=session("Day B - Volume", "Triceps focus", b,
                         "Lighter weight, higher reps. Chase the burn and the stretch, not the number."),
        cheat=cheat_rows(),
        sessionC=session("Day C - Mixed", "Press + pull", c,
                         "The shoulder-and-back day. Keep rest short, keep the tempo slow."),
        date=today)
    with open(OUT, "w") as f:
        f.write(html)
    print("wrote", OUT, len(html), "bytes")


def cheat_rows():
    rows = []
    for ex in EX:
        rows.append("<tr><td class='muted'>%d</td><td><b>%s</b></td><td>%s</td>"
                    "<td class='muted'>%s</td><td class='muted'>%s</td></tr>"
                    % (ex["n"], ex["name"], ex["sets"].replace(" each arm", " /arm"),
                       ex["rest"], ex["target"]))
    return "".join(rows)


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>One Dumbbell, Big Arms - a 12-week arm &amp; shoulder plan</title>
<style>
  :root {{
    --ink:#0F172A; --muted:#64748B; --line:#E5EBF3; --bg:#F6F8FC;
    --blue:#2563EB; --orange:#F97316; --green:#10B981; --card:#FFFFFF;
  }}
  * {{ box-sizing:border-box; }}
  html {{ scroll-behavior:smooth; }}
  body {{
    margin:0; background:var(--bg); color:var(--ink);
    font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    line-height:1.62; -webkit-font-smoothing:antialiased;
  }}
  .wrap {{ max-width:1120px; margin:0 auto; padding:0 22px 90px; }}
  h1,h2,h3,h4 {{ margin:0; line-height:1.22; letter-spacing:-0.015em; }}
  h2 {{ font-size:30px; margin:0 0 6px; }}
  h3 {{ font-size:22px; }}
  h4 {{ font-size:13px; text-transform:uppercase; letter-spacing:.09em; color:var(--muted); margin:0 0 8px; }}
  p {{ margin:0 0 12px; }}
  a {{ color:var(--blue); text-decoration:none; }}
  .muted {{ color:var(--muted); }}

  /* ---------- hero ---------- */
  .hero {{
    background:linear-gradient(160deg,#0B1220 0%,#16233A 55%,#1E2E4A 100%);
    color:#fff; border-radius:0 0 28px 28px; padding:54px 0 60px; margin-bottom:34px;
    position:relative; overflow:hidden;
  }}
  .hero:after {{
    content:""; position:absolute; right:-120px; top:-80px; width:460px; height:460px;
    background:radial-gradient(circle,rgba(249,115,22,.30),transparent 62%);
  }}
  .hero-grid {{ display:grid; grid-template-columns:1.15fr .85fr; gap:36px; align-items:center; }}
  .hero h1 {{ font-size:46px; letter-spacing:-0.03em; margin:10px 0 14px; }}
  .hero h1 span {{ color:#FDBA74; }}
  .hero p.lede {{ font-size:16.5px; color:#C7D2E2; max-width:52ch; }}
  .kicker {{
    display:inline-flex; align-items:center; gap:8px; font-size:11.5px; font-weight:800;
    letter-spacing:.13em; text-transform:uppercase; color:#FDBA74;
    border:1px solid rgba(253,186,116,.35); padding:6px 12px; border-radius:99px;
  }}
  .herostats {{ display:flex; gap:26px; margin-top:26px; flex-wrap:wrap; }}
  .herostats div b {{ display:block; font-size:20px; }}
  .herostats div span {{ font-size:11px; color:#93A4BE; text-transform:uppercase; letter-spacing:.08em; }}
  .herofig {{ background:#fff; border-radius:20px; padding:8px 4px 2px; box-shadow:0 18px 50px rgba(0,0,0,.32); }}

  /* ---------- layout ---------- */
  section {{ margin:44px 0 0; }}
  .card {{ background:var(--card); border:1px solid var(--line); border-radius:18px; padding:26px 28px; }}
  .grid2 {{ display:grid; grid-template-columns:1fr 1fr; gap:20px; }}
  .grid3 {{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }}
  .stat {{ background:var(--card); border:1px solid var(--line); border-radius:16px; padding:16px 18px; }}
  .stat b {{ font-size:22px; display:block; }}
  .stat span {{ font-size:11.5px; color:var(--muted); text-transform:uppercase; letter-spacing:.07em; }}
  .callout {{ border-left:4px solid var(--orange); background:#FFF7ED; border-radius:0 14px 14px 0; padding:16px 18px; }}
  .callout.blue {{ border-color:var(--blue); background:#EFF6FF; }}
  .callout.green {{ border-color:var(--green); background:#ECFDF5; }}
  .callout b {{ display:block; margin-bottom:4px; }}

  table.grid {{ width:100%; border-collapse:collapse; font-size:14px; }}
  table.grid th {{ text-align:left; font-size:11px; text-transform:uppercase; letter-spacing:.07em;
    color:var(--muted); border-bottom:1px solid var(--line); padding:8px 10px; }}
  table.grid td {{ padding:10px; border-bottom:1px solid #F1F5F9; }}

  ul.clean, ol.cues, ul.mistakes {{ margin:0; padding-left:18px; font-size:14px; }}
  ul.clean li, ol.cues li, ul.mistakes li {{ margin:0 0 7px; }}
  ul.clean li b {{ margin-right:6px; }}
  ul.clean li span {{ color:var(--muted); }}
  ul.mistakes li::marker {{ color:#E11D48; }}
  ol.cues li::marker {{ color:var(--blue); font-weight:800; }}

  /* ---------- exercises ---------- */
  .ex {{ background:var(--card); border:1px solid var(--line); border-radius:20px;
        padding:22px 22px 24px; margin:0 0 22px; scroll-margin-top:20px; }}
  .ex-head {{ display:flex; align-items:flex-start; gap:14px; margin-bottom:6px; }}
  .ex-num {{ flex:0 0 auto; width:44px; height:44px; border-radius:13px; background:#0F172A;
    color:#fff; font-weight:800; display:grid; place-items:center; font-size:15px; }}
  .ex-head h3 {{ font-size:23px; margin-bottom:6px; }}
  .ex-sub {{ display:flex; gap:8px; margin:0; flex-wrap:wrap; }}
  .pill {{ font-size:11px; font-weight:800; letter-spacing:.04em; text-transform:uppercase;
    background:#FFF1E6; color:#C2410C; border-radius:99px; padding:4px 10px; }}
  .pill.ghost {{ background:#F1F5F9; color:#475569; }}
  .ex-sets {{ margin-left:auto; display:flex; gap:18px; text-align:right; }}
  .ex-sets b {{ display:block; font-size:14px; }}
  .ex-sets span {{ font-size:10.5px; color:var(--muted); text-transform:uppercase; letter-spacing:.07em; }}
  .ex-fig {{ background:#F8FAFC; border:1px solid #EEF2F8; border-radius:14px; padding:6px 4px; margin:14px 0 16px; }}
  .ex-fig svg {{ display:block; width:100%; height:auto; }}
  .ex-body {{ display:grid; grid-template-columns:1.35fr .8fr; gap:26px; }}
  .ex-body h4 {{ margin-top:12px; }}
  .ex-body h4:first-child {{ margin-top:0; }}
  .ex-side {{ background:#FBFCFE; border:1px solid #EEF2F8; border-radius:14px; padding:14px 16px; align-self:start; }}

  /* ---------- sessions ---------- */
  .session {{ background:var(--card); border:1px solid var(--line); border-radius:16px; padding:18px; }}
  .session-head {{ display:flex; align-items:baseline; justify-content:space-between; gap:10px; margin-bottom:8px; }}
  .session-head h4 {{ margin:0; font-size:14px; color:var(--ink); text-transform:none; letter-spacing:0; font-size:16px; }}
  .session-head span {{ font-size:11px; color:var(--muted); text-transform:uppercase; letter-spacing:.07em; }}
  table.sestable {{ width:100%; border-collapse:collapse; font-size:13.5px; }}
  table.sestable td {{ padding:7px 0; border-bottom:1px solid #F1F5F9; }}
  table.sestable td:nth-child(2) {{ text-align:right; white-space:nowrap; padding-left:10px; }}
  table.sestable td:nth-child(3) {{ text-align:right; white-space:nowrap; padding-left:10px; font-size:12px; }}
  .session-note {{ font-size:12.5px; color:var(--muted); margin:10px 0 0; }}

  /* ---------- misc ---------- */
  .toc {{ display:flex; flex-wrap:wrap; gap:8px; }}
  .toc a {{ font-size:12.5px; font-weight:700; background:#fff; border:1px solid var(--line);
    border-radius:99px; padding:7px 13px; color:#334155; }}
  .toc a:hover {{ border-color:var(--blue); color:var(--blue); }}
  .steps {{ counter-reset:s; list-style:none; padding:0; margin:0; }}
  .steps li {{ counter-increment:s; position:relative; padding-left:44px; margin-bottom:16px; }}
  .steps li:before {{ content:counter(s); position:absolute; left:0; top:0; width:30px; height:30px;
    border-radius:9px; background:#EFF6FF; color:var(--blue); font-weight:800;
    display:grid; place-items:center; font-size:13px; }}
  .steps b {{ display:block; }}
  .steps span {{ color:var(--muted); font-size:14px; }}
  .foot {{ margin-top:40px; font-size:12.5px; color:var(--muted); text-align:center; }}
  @media (max-width:860px) {{
    .hero-grid, .grid2, .grid3, .ex-body {{ grid-template-columns:1fr; }}
    .hero h1 {{ font-size:34px; }}
    .ex-sets {{ display:none; }}
    .wrap {{ padding:0 14px 70px; }}
    .card, .ex {{ padding:18px; }}
  }}
  @media print {{
    body {{ background:#fff; }}
    .hero {{ background:#fff; color:#000; border:1px solid #ccc; }}
    .hero p.lede, .herostats div span {{ color:#333; }}
    .ex {{ break-inside:avoid; page-break-inside:avoid; }}
  }}
</style>
</head>
<body>

<header class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="kicker">1 dumbbell &middot; 5 lb plates &middot; 12 weeks</span>
      <h1>Big arms from<br><span>one dumbbell.</span></h1>
      <p class="lede">You do not need a rack of weights. You need the right five movements,
        a tempo you can control, and enough food to grow. This is the plan for your
        biceps, triceps and shoulders - drawn out so you can copy the positions exactly.</p>
      <div class="herostats">
        <div><b>3x</b><span>sessions / week</span></div>
        <div><b>35 min</b><span>per session</span></div>
        <div><b>10</b><span>exercises</span></div>
        <div><b>5 lb</b><span>plate steps</span></div>
      </div>
    </div>
    <div class="herofig">{hero}</div>
  </div>
</header>

<div class="wrap">

  <nav class="toc">
    <a href="#start">Start here</a>
    <a href="#load">Loading the dumbbell</a>
    <a href="#week">Your week</a>
    <a href="#sessions">The 3 sessions</a>
    <a href="#moves">10 exercises (with drawings)</a>
    <a href="#cheat">Cheat sheet</a>
    <a href="#grow">Eating to grow</a>
    <a href="#rules">Form rules</a>
  </nav>

  <section id="start">
    <h2>Start here: how this plan is built</h2>
    <p class="muted" style="max-width:70ch">At 175 cm and ~82 kg your frame can carry a lot of muscle - the arms just
      need a reason to grow. That means three things: enough total volume on the biceps,
      triceps and delts; a slow, controlled lowering on every rep; and a small calorie
      surplus so your body has something to build with.</p>
    <div class="grid3" style="margin-top:18px">
      <div class="stat"><b>Train the 3 heads</b><span>Biceps, triceps, delts</span>
        <p class="muted" style="font-size:13.5px;margin:8px 0 0">Triceps are ~2/3 of your upper-arm size, so arm day
        is mostly triceps day.</p></div>
      <div class="stat"><b>Tempo over weight</b><span>3 s down &middot; 1 s squeeze</span>
        <p class="muted" style="font-size:13.5px;margin:8px 0 0">With light plates, slow reps are your way to add
        difficulty without adding plates.</p></div>
      <div class="stat"><b>Eat to build</b><span>+250-350 kcal / day</span>
        <p class="muted" style="font-size:13.5px;margin:8px 0 0">Aim for ~130-150 g of protein daily. Muscle needs raw
        material.</p></div>
    </div>
    <div class="callout" style="margin-top:20px">
      <b>One dumbbell, one side at a time</b>
      Everything here is written for a single dumbbell: you work your weaker arm first,
      then match that exact rep count with your stronger arm. This stops the strong side
      from quietly running away with the show.
    </div>
  </section>

  <section id="load">
    <h2>Loading your dumbbell</h2>
    <div class="grid2">
      <div class="card">
        <h4>The dumbbell</h4>
        {plates}
        <p class="muted" style="font-size:13.5px">Plates go on evenly - same number each side - then spin the
        collars down tight. Never lift with one side loaded only: the bar will bend and the plates can slip.</p>
      </div>
      <div class="card">
        <h4>Work it out</h4>
        {loadtable}
        <p class="muted" style="font-size:13px;margin-top:10px">A 5 lb jump on one plate changes the total by ~10 lb.
        Use that jump only when you can hit the top of the rep range with perfect form.</p>
      </div>
    </div>
    <div class="callout blue" style="margin-top:18px">
      <b>Your rule for adding plates</b>
      Hit the top of the rep range on <i>all</i> sets with a clean 3-second lowering, two sessions in a row &rarr;
      add one plate per side next time. If form gets sloppy before the last rep, stay at that weight.
    </div>
  </section>

  <section id="week">
    <h2>Your week</h2>
    <p class="muted" style="max-width:68ch">Three lifting days, alternating so the arms get 48 hours between
      sessions, plus easy walking. Walk on the off days: it helps recovery and keeps fat gain in check while you
      eat to grow.</p>
    <div class="card" style="margin-top:16px">{week}</div>
    <div class="grid2" style="margin-top:18px">
      <div class="card">
        <h4>How hard should each set be?</h4>
        <div style="display:flex;gap:18px;align-items:center">
          {donut_w}
          <p class="muted" style="font-size:13.5px;margin:0">Stop each set with <b>1-2 good reps left</b>.
          If you could do 5 more, the dumbbell is too light - slow the lowering down or add a plate.
          Never grind to total failure on every set; save that for the last set of curls.</p>
        </div>
      </div>
      <div class="card">
        <h4>Rest periods</h4>
        <div style="display:flex;gap:18px;align-items:center">
          {donut_r}
          <p class="muted" style="font-size:13.5px;margin:0"><b>60-75 s</b> for the big lifts (press, row,
          curls), <b>45 s</b> for raises and kickbacks. Short enough to keep the pump, long enough to keep the weight.</p>
        </div>
      </div>
    </div>
    <div class="card" style="margin-top:18px">
      <h4>Warm-up (5 minutes, every session)</h4>
      <ul class="clean">{warm}</ul>
    </div>
  </section>

  <section id="sessions">
    <h2>The three sessions</h2>
    <p class="muted">Each session is about 30-35 minutes. Same warm-up every time; the order matters - the
      heaviest compound movement goes first while you are fresh.</p>
    <div class="grid3" style="margin-top:16px">
      {sessionA}
      {sessionB}
      {sessionC}
    </div>
    <div class="callout green" style="margin-top:18px">
      <b>Simple progression over 12 weeks</b>
      Weeks 1-2: learn the positions with the lightest load. Weeks 3-6: add a plate when you earn it.
      Weeks 7-10: slow the lowering to 4 seconds - same weight, harder set. Weeks 11-12: back off to
      half the sets to recover, then test your curls for reps.
    </div>
  </section>

  <section id="moves">
    <h2>The 10 exercises</h2>
    <p class="muted" style="max-width:70ch">Every exercise is drawn twice: the start position and the finish
      position, with the working muscle marked in orange. The blue dashed arrow shows the path the dumbbell
      should travel.</p>
    <div class="grid2" style="margin:18px 0 24px">
      <div class="card">
        <h4>Weekly emphasis in this plan</h4>
        {musclemap}
      </div>
      <div class="card">
        <h4>How to read a drawing</h4>
        <ul class="clean">
          <li><b style="color:#F97316">Orange shape</b><span>The muscle you should feel working.</span></li>
          <li><b style="color:#2563EB">Blue dashed arrow</b><span>The path the dumbbell travels.</span></li>
          <li><b style="color:#F97316">Orange arc</b><span>The joint that moves - and only that joint.</span></li>
          <li><b>Grey figure</b><span>The far-side arm or leg, shown lighter behind you.</span></li>
          <li><b>Black tag</b><span>The key thing to get right, bottom-left of each panel.</span></li>
        </ul>
      </div>
    </div>
    {exercises}
  </section>

  <section id="cheat">
    <h2>Gym cheat sheet</h2>
    <p class="muted">Screenshot this one. It is the whole plan on a single table.</p>
    <div class="card" style="margin-top:14px;overflow-x:auto">
      <table class="grid">
        <thead><tr><th>#</th><th>Exercise</th><th>Sets x reps</th><th>Rest</th><th>Main muscle</th></tr></thead>
        <tbody>{cheat}</tbody>
      </table>
    </div>
  </section>

  <section id="grow">
    <h2>Eating to grow a bulky arm</h2>
    <p class="muted" style="max-width:70ch">Training is the signal; food is the material. At your size your
      maintenance is roughly 2,400-2,700 kcal depending on how much you walk. Add 250-350 kcal on top and hold
      it for 12 weeks.</p>
    <div class="grid2" style="margin-top:16px">
      <div class="card">
        <h4>Daily targets</h4>
        <table class="grid"><tbody>
          <tr><td><b>Protein</b></td><td>130-150 g</td><td class="muted">~1.6 g per kg of bodyweight</td></tr>
          <tr><td><b>Calories</b></td><td>2,650-2,950</td><td class="muted">maintenance + 250-350</td></tr>
          <tr><td><b>Water</b></td><td>2.5-3 L</td><td class="muted">more on hot days</td></tr>
          <tr><td><b>Sleep</b></td><td>7-8 h</td><td class="muted">where the growth actually happens</td></tr>
        </tbody></table>
      </div>
      <div class="card">
        <h4>Easy protein, no scale needed</h4>
        <ul class="clean">
          <li><b>4 eggs</b><span>= ~24 g protein</span></li>
          <li><b>1 chicken breast</b><span>= ~30 g</span></li>
          <li><b>1 can of tuna</b><span>= ~25 g</span></li>
          <li><b>1 cup of Greek yogurt</b><span>= ~20 g</span></li>
          <li><b>1 scoop of whey</b><span>= ~24 g (optional)</span></li>
          <li><b>1 cup of cooked rice + beans</b><span>= ~14 g + carbs for fuel</span></li>
        </ul>
        <p class="muted" style="font-size:13px">Weigh yourself twice a week, same time of day. Gaining
        0.25-0.5 kg per week is the sweet spot: mostly muscle, minimal fat.</p>
      </div>
    </div>
  </section>

  <section id="rules">
    <h2>Form rules that stop injuries</h2>
    <div class="grid2">
      <div class="card">
        <ol class="steps">
          <li><b>Elbows follow the shoulder, not the wrist</b>
            <span>In every curl the elbow stays under your shoulder. When it drifts forward, your front
            delt takes over and the bicep gets a holiday.</span></li>
          <li><b>Lowering is the growth rep</b>
            <span>Take 3 seconds on the way down. Most lifters lose their results by dropping the weight.</span></li>
          <li><b>Ribs down, glutes tight</b>
            <span>This gives you a stable trunk for pressing overhead instead of arching your lower back.</span></li>
          <li><b>Stop when the shape goes</b>
            <span>If you have to swing or lean, the set is over. A clean 8 beats a sloppy 12.</span></li>
        </ol>
      </div>
      <div class="card">
        <h4>Watch for these</h4>
        <ul class="mistakes">
          <li><b>Sharp shoulder pain</b> - especially when raising the arm sideways. Stop the raises, work
            the press instead, and get it checked if it lasts a week.</li>
          <li><b>Elbow pain on curls</b> - usually too much weight, too fast. Drop a plate and slow down.</li>
          <li><b>Numbness or tingling in the hands</b> - stop the set, shake it out, and mention it to a doctor.</li>
          <li><b>Lower-back ache after rows or pressing</b> - you are arching. Lighten the load and
            re-check your hinge.</li>
        </ul>
        <p class="muted" style="font-size:13px">This is general training guidance, not medical advice.
        If you have a heart condition, high blood pressure, joint injury or you have been inactive for a long
        time, check with a doctor before starting.</p>
      </div>
    </div>
  </section>

  <p class="foot">Built for one dumbbell and 5 lb plates &middot; page generated {date}<br>
    Print this page to take the drawings to your training spot.</p>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    build()
