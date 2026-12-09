"""Build the 'One Dumbbell Circuit' Chrome extension (Manifest V3).

Emits:
  extension/manifest.json
  extension/popup.html          <- self-contained popup (inlined CSS/JS/SVG)
  extension/guide.html          <- full illustrated guide, opened in a tab
  extension/icons/icon{16,32,48,128}.png
"""
import json, os, sys, math, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
OUT = os.path.join(ROOT, "extension")
NS = "http://www.w3.org/2000/svg"

from figure_lib import (txt, dumbbell, capsule, body, blob, head, WHITE, DARK, MID,
                        ORANGE, BLUE, smooth)
import circuit_figs as CF
import guide_data as GD


# --------------------------------------------------------------------- icons
def icon_svg(size=128):
    s = size / 128.0
    c = 64
    return (
        '<svg xmlns="%s" viewBox="0 0 128 128" width="%d" height="%d">'
        '<rect width="128" height="128" rx="28" fill="#0F172A"/>'
        '<g transform="translate(%d %d) scale(%.3f) translate(-64 -64)">'
        % (NS, size, size, c, c, 1.0)
        + '<g transform="translate(64 60) rotate(-14) scale(0.94)">'
        + dumbbell((0, 0), 0, plates=2, plate_h=44, plate_w=11, gap=2.4,
                   bar_half=26, bar_h=8)
        + '</g>'
        + '<path d="M 26 96 q 40 -16 78 -4" fill="none" stroke="%s" stroke-width="5" '
          'stroke-linecap="round" opacity="0.9"/>' % ORANGE
        + '</g></svg>')


def render_png(svg, out, width):
    """Rasterise SVG with @resvg/resvg-js (installed next to the render helper)."""
    from rsvg import render_svg
    render_svg(svg, out, width=width)


def write_icons():
    d = os.path.join(OUT, "icons")
    os.makedirs(d, exist_ok=True)
    tmp = os.path.join(tempfile.gettempdir(), "iconbuild")
    os.makedirs(tmp, exist_ok=True)
    for size in (16, 32, 48, 128):
        svg_path = os.path.join(tmp, "i%d.svg" % size)
        with open(svg_path, "w") as f:
            f.write(icon_svg(size))
        png = os.path.join(d, "icon%d.png" % size)
        render_png(open(svg_path).read(), png, size)
    print("icons written")


# ------------------------------------------------------------------ manifest
MANIFEST = {
    "manifest_version": 3,
    "name": "One Dumbbell Circuit",
    "version": "2.0.0",
    "description": "A 3-round, 7-move single-dumbbell circuit for arms, shoulders "
                   "and chest - with illustrated form guides and a built-in round timer.",
    "action": {
        "default_title": "One Dumbbell Circuit",
        "default_popup": "popup.html",
        "default_icon": {"16": "icons/icon16.png", "32": "icons/icon32.png",
                         "48": "icons/icon48.png", "128": "icons/icon128.png"}
    },
    "icons": {"16": "icons/icon16.png", "32": "icons/icon32.png",
              "48": "icons/icon48.png", "128": "icons/icon128.png"},
    "permissions": ["storage"],
    "action_default_area": None
}
MANIFEST.pop("action_default_area")


def write_manifest():
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(MANIFEST, f, indent=2)
        f.write("\n")


# --------------------------------------------------------------- popup HTML
POPUP_CSS = """
/* ---------- base ---------- */
*{box-sizing:border-box}
html,body{margin:0}
body{
  width:400px; max-height:600px; overflow-y:auto; background:#F4F7FB; color:#0F172A;
  font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  font-size:13px; line-height:1.5; -webkit-font-smoothing:antialiased;
}
body::-webkit-scrollbar{width:9px}
body::-webkit-scrollbar-thumb{background:#CBD5E1;border-radius:9px}
body::-webkit-scrollbar-track{background:transparent}
h1,h2,h3,h4,p{margin:0}
button{font-family:inherit}

/* ---------- header ---------- */
header{
  position:sticky; top:0; z-index:5; padding:13px 14px 11px;
  background:linear-gradient(150deg,#0B1220,#17243B 60%,#1E2E4A);
  color:#fff; border-radius:0 0 16px 16px; box-shadow:0 6px 18px rgba(15,23,42,.18);
}
.head-row{display:flex;align-items:center;gap:10px}
.logo{width:32px;height:32px;border-radius:9px;background:#fff;display:grid;place-items:center;flex:0 0 auto}
.logo svg{width:24px;height:24px;display:block}
header h1{font-size:14.5px;font-weight:800;letter-spacing:-.01em;line-height:1.25}
header .sub{font-size:10.5px;color:#A9BAD3;letter-spacing:.02em}
headera:link,header a:visited{color:#FDBA74;text-decoration:none}
.hbtns{margin-left:auto;display:flex;gap:6px}
.hbtn{
  border:1px solid rgba(255,255,255,.22); background:rgba(255,255,255,.06); color:#fff;
  border-radius:8px; padding:5px 8px; font-size:10.5px; font-weight:700; cursor:pointer;
}
.hbtn:hover{background:rgba(255,255,255,.16)}

/* ---------- round strip ---------- */
.rounds{display:flex;gap:6px;margin:12px 0 0}
.round{
  flex:1; border:1px solid #E2E8F0; background:#fff; border-radius:11px; padding:7px 8px;
  cursor:pointer; text-align:left; transition:.15s border-color,.15s box-shadow;
}
.round b{display:block;font-size:11px;font-weight:800}
.round span{font-size:9.5px;color:#64748B}
.round[aria-pressed="true"]{border-color:#2563EB;box-shadow:0 0 0 3px rgba(37,99,235,.13)}
.round.done{background:#F0FDF4;border-color:#86EFAC}
.round.done b{color:#15803D}

/* ---------- body ---------- */
main{padding:12px 12px 0}
.timerbar{
  display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #E2E8F0;
  border-radius:14px;padding:9px 11px;margin-bottom:12px;
}
.time{font-variant-numeric:tabular-nums;font-size:22px;font-weight:800;letter-spacing:-.02em;min-width:74px}
.time.rest{color:#C2410C}
.tlabel{font-size:9.5px;text-transform:uppercase;letter-spacing:.09em;color:#64748B;font-weight:800}
.tart{margin-left:auto;display:flex;gap:6px}
.btn{border:0;border-radius:9px;padding:8px 11px;font-size:11.5px;font-weight:800;cursor:pointer}
.btn.primary{background:#2563EB;color:#fff}
.btn.primary:hover{background:#1D4ED8}
.btn.ghost{background:#EEF2F7;color:#334155}
.btn.ghost:hover{background:#E2E8F0}
.btn:disabled{opacity:.45;cursor:not-allowed}

/* ---------- move cards ---------- */
.move{background:#fff;border:1px solid #E2E8F0;border-radius:14px;margin-bottom:10px;overflow:hidden}
.move.current{border-color:#2563EB;box-shadow:0 0 0 3px rgba(37,99,235,.12)}
.mv-head{display:flex;align-items:center;gap:9px;padding:9px 11px;cursor:pointer;user-select:none}
.mv-num{
  width:24px;height:24px;border-radius:7px;background:#0F172A;color:#fff;font-size:11px;
  font-weight:800;display:grid;place-items:center;flex:0 0 auto;
}
.mv-name{font-size:12.5px;font-weight:800;line-height:1.25}
.mv-target{font-size:10px;color:#64748B}
.mv-reps{margin-left:auto;text-align:right;flex:0 0 auto}
.mv-reps b{font-size:11.5px;display:block}
.mv-reps span{font-size:9px;color:#64748B;text-transform:uppercase;letter-spacing:.06em}
.chev{width:14px;height:14px;flex:0 0 auto;transition:.2s transform;color:#94A3B8}
.move.open .chev{transform:rotate(180deg)}
.mv-body{display:none;padding:0 11px 11px}
.move.open .mv-body{display:block}
.fig{background:#F8FAFC;border:1px solid #EEF2F8;border-radius:10px;padding:3px 2px;margin:2px 0 8px}
.fig svg{display:block;width:100%;height:auto}
.cue{display:flex;gap:7px;font-size:11.5px;margin-bottom:3px;color:#334155}
.cue i{
  font-style:normal;font-weight:800;color:#2563EB;flex:0 0 auto;width:13px;text-align:right;
}
.doserow{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}
.chip{
  font-size:9.5px;font-weight:800;letter-spacing:.03em;text-transform:uppercase;
  border-radius:99px;padding:3px 8px;background:#FFF1E6;color:#C2410C;
}
.chip.ghost{background:#F1F5F9;color:#475569}
.markdone{margin-top:9px;width:100%}

/* ---------- footer ---------- */
footer{padding:4px 12px 14px;display:flex;flex-direction:column;gap:8px}
.linkbtn{
  display:flex;align-items:center;justify-content:center;gap:6px;background:#fff;
  border:1px solid #E2E8F0;border-radius:11px;padding:9px;font-size:11.5px;font-weight:800;
  color:#1E293B;cursor:pointer;text-decoration:none;
}
.linkbtn:hover{border-color:#2563EB;color:#2563EB}
.fineprint{text-align:center;font-size:9.5px;color:#94A3B8;line-height:1.5}
.toast{
  position:fixed;left:50%;bottom:12px;transform:translate(-50%,20px);opacity:0;
  background:#0F172A;color:#fff;font-size:11px;font-weight:700;padding:8px 14px;
  border-radius:99px;transition:.25s;pointer-events:none;z-index:20;
}
.toast.show{opacity:1;transform:translate(-50%,0)}
"""

POPUP_JS = """
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
const KEY = 'odc-state-v2';
const DEF = { round: 1, done: {}, open: null, rest: 90 };

let state = Object.assign({}, DEF);
let ticker = null, remaining = 0, running = false, restMode = false;

function save() {
  try { chrome.storage.local.set({ [KEY]: state }); } catch (e) {}
}
function load(cb) {
  try {
    chrome.storage.local.get(KEY, o => {
      state = Object.assign({}, DEF, (o && o[KEY]) || {});
      cb();
    });
  } catch (e) { cb(); }
}
function keyOf(round, i) { return 'r' + round + '-' + i; }

function fmt(s) {
  s = Math.max(0, Math.round(s));
  return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
}

function renderRounds() {
  $$('.round').forEach(b => {
    const r = +b.dataset.round;
    b.setAttribute('aria-pressed', String(r === state.round));
    const total = +b.dataset.total, done = countDone(r);
    b.classList.toggle('done', done === total);
    $('span', b).textContent = done + '/' + total + ' done';
  });
}
function countDone(r) {
  return $$('.move').filter(m => state.done[keyOf(r, m.dataset.idx)]).length;
}

function renderMoves() {
  $$('.move').forEach(m => {
    const i = m.dataset.idx;
    const isDone = !!state.done[keyOf(state.round, i)];
    m.classList.toggle('done', isDone);
    m.classList.toggle('open', state.open === i);
    m.classList.toggle('current', currentIdx() === +i);
    const btn = $('.markdone', m);
    btn.textContent = isDone ? 'Done ✓  (tap to undo)' : 'Mark this set done';
    btn.classList.toggle('primary', !isDone);
    btn.classList.toggle('ghost', isDone);
  });
}
function currentIdx() {
  const m = $$('.move');
  for (let i = 0; i < m.length; i++) if (!state.done[keyOf(state.round, i)]) return i;
  return m.length - 1;
}

function renderTimer() {
  $('#time').textContent = fmt(remaining);
  $('#time').classList.toggle('rest', restMode);
  $('#tlabel').textContent = restMode ? 'Rest' : 'Ready';
  $('#startBtn').textContent = running ? 'Pause' : (remaining === 0 ? 'Start' : 'Resume');
  $('#startBtn').disabled = remaining === 0 && !restMode && !running;
  $('#resetBtn').disabled = !running && remaining === 0 && !restMode;
}

function setTimer(sec, rest) {
  clearInterval(ticker); running = false;
  remaining = sec; restMode = rest;
  $('#time').classList.toggle('rest', rest);
  $('#tlabel').textContent = rest ? 'Rest' : 'Ready';
  renderTimer();
}

function toggleTimer() {
  if (running) {
    clearInterval(ticker); running = false; renderTimer(); return;
  }
  if (remaining <= 0) return;
  running = true;
  ticker = setInterval(() => {
    remaining -= 1;
    if (remaining <= 0) {
      clearInterval(ticker); running = false; remaining = 0;
      $('#tlabel').textContent = restMode ? 'Rest done' : 'Set done';
      beep(restMode);
    }
    renderTimer();
  }, 1000);
  renderTimer();
}

function beep(rest) {
  try {
    const A = window.AudioContext || window.webkitAudioContext;
    if (!A) return;
    const c = new A(), o = c.createOscillator(), g = c.createGain();
    o.type = 'sine';
    o.frequency.value = rest ? 520 : 880;
    g.gain.value = 0.06;
    o.connect(g); g.connect(c.destination);
    o.start();
    setTimeout(() => { o.stop(); c.close(); }, rest ? 550 : 260);
  } catch (e) {}
}

function toast(msg) {
  const t = $('#toast');
  t.textContent = msg; t.classList.add('show');
  clearTimeout(t._t);
  t._t = setTimeout(() => t.classList.remove('show'), 1600);
}

let inited = false;
function init() {
  if (inited) return;
  inited = true;
  load(() => {
    $$('.round').forEach(b => b.addEventListener('click', () => {
      state.round = +b.dataset.round; save(); renderRounds(); renderMoves();
    }));

    $$('.move').forEach(m => {
      $('.mv-head', m).addEventListener('click', () => {
        const i = m.dataset.idx;
        state.open = (state.open === i) ? null : i;
        save(); renderMoves();
      });
      $('.markdone', m).addEventListener('click', e => {
        e.stopPropagation();
        const i = m.dataset.idx, k = keyOf(state.round, i);
        const wasDone = !!state.done[k];
        if (wasDone) delete state.done[k];
        else state.done[k] = true;
        save();
        if (!wasDone) {
          const isLast = countDone(state.round) === +$$('.move').length;
          if (isLast) { toast('Round ' + state.round + ' complete'); setTimer(120, true); }
          else setTimer(90, true);
        }
        renderRounds(); renderMoves();
      });
    });

    $('#startBtn').addEventListener('click', toggleTimer);
    $('#resetBtn').addEventListener('click', () => setTimer(0, false));
    $('#rest90').addEventListener('click', () => setTimer(90, true));
    $('#rest120').addEventListener('click', () => setTimer(120, true));
    $('#resetRound').addEventListener('click', () => {
      Object.keys(state.done).forEach(k => { if (k.startsWith('r' + state.round + '-')) delete state.done[k]; });
      save(); renderRounds(); renderMoves(); toast('Round ' + state.round + ' cleared');
    });
    $('#openGuide').addEventListener('click', () => {
      try { chrome.tabs.create({ url: chrome.runtime.getURL('guide.html') }); }
      catch (e) { window.open('guide.html', '_blank'); }
    });

    renderRounds(); renderMoves(); renderTimer();
  });
}
document.addEventListener('DOMContentLoaded', init);
"""


def figures(compact):
    CF.COMPACT = compact
    try:
        return {k: f() for k, f in CF.ALL}
    finally:
        CF.COMPACT = False


def popup_html():
    figs = figures(compact=True)
    ROUNDS = [("1", "12-20 reps", "burn, 2-3 in tank"),
              ("2", "12-20 reps", "save gas"),
              ("3", "to technical failure", "strict only")]
    rounds_html = "".join(
        '<button class="round" data-round="%s" data-total="%d" aria-pressed="false">'
        "<b>Round %s</b><span>%s/%d done</span></button>"
        % (n, len(GD.MOVES), n, 0, len(GD.MOVES)) for n, _, _ in ROUNDS)

    cards = []
    for i, mv in enumerate(GD.MOVES):
        cues = "".join('<div class="cue"><i>%d</i><span>%s</span></div>' % (n + 1, c)
                       for n, c in enumerate(mv["cues"][:3]))
        cards.append("""
      <article class="move" data-idx="{i}">
        <div class="mv-head">
          <div class="mv-num">{n}</div>
          <div>
            <div class="mv-name">{name}</div>
            <div class="mv-target">{target}</div>
          </div>
          <div class="mv-reps"><b>{reps}</b><span>reps</span></div>
          <svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor"
               stroke-width="2.5" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg>
        </div>
        <div class="mv-body">
          <div class="fig">{fig}</div>
          {cues}
          <div class="doserow"><span class="chip">{muscle}</span>
            <span class="chip ghost">{note}</span></div>
          <button class="btn ghost markdone">Mark this set done</button>
        </div>
      </article>""".format(i=i, n=i + 1, name=mv["name"], target=mv["target"],
                          reps=mv["reps"], fig=figs[mv["key"]], cues=cues,
                          muscle=mv["muscle"], note=mv["note"]))

    logo = ('<svg viewBox="0 0 128 128"><rect width="128" height="128" rx="30" fill="#0F172A"/>'
            '<g transform="translate(64 64) rotate(-18) scale(1.5)">'
            + dumbbell((0, 0), 0, plates=2, plate_h=30, plate_w=8, gap=2,
                       bar_half=18, bar_h=6)
            + '</g></svg>')

    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>One Dumbbell Circuit</title>
<style>%(css)s</style>
</head>
<body>
<header>
  <div class="head-row">
    <div class="logo">%(logo)s</div>
    <div>
      <h1>One Dumbbell Circuit</h1>
      <div class="sub">Arms &middot; Shoulders &middot; Chest &nbsp;|&nbsp; 3 rounds, 7 moves</div>
    </div>
    <div class="hbtns">
      <button class="hbtn" id="resetRound" title="Clear this round's ticks">Clear</button>
    </div>
  </div>
  <div class="rounds">%(rounds)s</div>
</header>

<main>
  <div class="timerbar">
    <div>
      <div class="time" id="time">00:00</div>
      <div class="tlabel" id="tlabel">Ready</div>
    </div>
    <div class="tart">
      <button class="btn primary" id="startBtn" disabled>Start</button>
      <button class="btn ghost" id="resetBtn" disabled>Reset</button>
    </div>
  </div>

  <div class="doserow" style="margin:-4px 0 10px">
    <button class="btn ghost" id="rest90" style="font-size:10.5px">Rest 90 s</button>
    <button class="btn ghost" id="rest120" style="font-size:10.5px">Rest 2 min</button>
  </div>

  %(cards)s
</main>

<footer>
  <a class="linkbtn" id="openGuide" href="#">Open the full illustrated guide &rarr;</a>
  <div class="fineprint">
    Round 1-2: leave 2-3 reps in the tank &middot; Round 3: push to technical failure.<br>
    Lower every rep for 3 seconds. Stop the set the moment form breaks.
  </div>
</footer>
<div class="toast" id="toast"></div>
<script src="popup.js"></script>
</body>
</html>
""" % dict(css=POPUP_CSS, logo=logo, rounds=rounds_html, cards="".join(cards))


# --------------------------------------------------------------- guide page
POSTER_CSS = """
*{box-sizing:border-box}
body{
  margin:0;background:#E7EDF5;color:#16233A;
  font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased;line-height:1.5;
}
.sheet{
  max-width:1120px;margin:22px auto;background:#fff;border-radius:20px;overflow:hidden;
  box-shadow:0 18px 50px rgba(15,23,42,.13);
}
/* ---------- title block ---------- */
.title{background:#22364F;color:#fff;text-align:center;padding:26px 24px 24px}
.title h1{margin:0;font-size:31px;letter-spacing:-.01em;text-transform:uppercase;font-weight:800}
.title p{margin:8px 0 0;color:#C9D6E6;font-size:15px;font-weight:500}
/* ---------- rounds strip ---------- */
.rounds-wrap{padding:16px 22px 0}
.rounds{
  border:2px solid #22364F;border-radius:14px;padding:12px 14px 13px;background:#fff;
}
.rounds h2{
  margin:-26px auto 10px;width:max-content;background:#22364F;color:#fff;font-size:12.5px;
  letter-spacing:.09em;text-transform:uppercase;padding:5px 16px;border-radius:99px;font-weight:800;
}
.rounds ol{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;list-style:none;margin:0;padding:0}
.rounds li{display:flex;gap:10px;align-items:flex-start}
.rnum{
  flex:0 0 auto;width:26px;height:26px;border-radius:50%;background:#2563EB;color:#fff;
  font-weight:800;font-size:12.5px;display:grid;place-items:center;margin-top:1px;
}
.rounds b{display:block;font-size:13px;text-transform:uppercase;letter-spacing:.02em}
.rounds span{font-size:12px;color:#5A6B80}
/* ---------- grid of moves ---------- */
.grid{
  display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:16px 22px 0;
}
.card{
  border:2px solid #22364F;border-radius:12px;overflow:hidden;background:#fff;
  display:flex;flex-direction:column;
}
.card.wide{grid-column:span 3;border-color:#E4572E;box-shadow:0 0 0 3px rgba(228,87,46,.12)}
.card h3{
  margin:0;background:#22364F;color:#fff;font-size:13px;text-transform:uppercase;
  letter-spacing:.02em;padding:8px 12px;text-align:center;font-weight:800;
  display:flex;align-items:center;justify-content:center;gap:7px;
}
.card h3 .n{
  width:19px;height:19px;border-radius:50%;background:#fff;color:#22364F;
  font-size:11px;display:grid;place-items:center;flex:0 0 auto;
}
.card.wide h3{background:#E4572E}
.card.wide h3 .n{color:#E4572E}
.tgt{
  margin:0;font-size:11.5px;color:#334155;padding:7px 12px 0;
}
.tgt b{font-weight:800}
.fig{background:#F7FAFD;margin:6px 8px 0;border-radius:8px;padding:2px}
.fig svg{display:block;width:100%;height:auto}
.desc{
  margin:6px 12px 11px;font-size:11.5px;color:#3B4A5D;text-align:center;line-height:1.45;
}
.desc b{color:#16233A}
.card.wide .split{display:grid;grid-template-columns:1fr 2.1fr 1fr;gap:10px;align-items:center;
  padding:2px 12px 12px}
.card.wide .tgt{padding:10px 0 0}
.card.wide .desc{margin:0;text-align:left;padding:0}
/* ---------- footer ---------- */
.coach{background:#22364F;color:#fff;margin:18px 0 0;padding:18px 24px 22px}
.coach h2{
  margin:-34px auto 12px;width:max-content;background:#22364F;color:#fff;font-size:12.5px;
  letter-spacing:.09em;text-transform:uppercase;padding:5px 16px;border-radius:99px;
  border:2px solid #fff;font-weight:800;
}
.coach p{margin:0 0 7px;font-size:12px;color:#D6E1EE;line-height:1.55}
.coach b{color:#fff}
.coach .tagline{color:#FDBA74}
@media (max-width:900px){
  .grid{grid-template-columns:repeat(2,1fr)}
  .card.wide{grid-column:span 2}
  .card.wide .split{grid-template-columns:1fr}
  .rounds ol{grid-template-columns:1fr}
  .title h1{font-size:22px}
}
@media print{
  body{background:#fff}
  .sheet{margin:0;box-shadow:none;border-radius:0}
  .grid{grid-template-columns:repeat(3,1fr)}
  .card{break-inside:avoid}
}
"""


def guide_html():
    figs = figures(compact=False)
    cards = []
    for i, mv in enumerate(GD.MOVES):
        wide = (i == 6)
        cls = "card wide" if wide else "card"
        if wide:
            body = ('<div class="split"><p class="tgt"><b>Targeted muscles:</b><br>%s</p>'
                    '<div class="fig">%s</div><p class="desc">%s</p></div>'
                    % (mv["target"], figs[mv["key"]], mv["desc"]))
        else:
            body = ('<p class="tgt"><b>Targeted muscles:</b> %s</p>'
                    '<div class="fig">%s</div><p class="desc">%s</p>'
                    % (mv["desc_target"], figs[mv["key"]], mv["desc"]))
        cards.append("""<article class="%s">
      <h3><span class="n">%d</span>%s</h3>
      %s
    </article>""" % (cls, i + 1, mv["name"], body))

    rounds = "".join(
        '<li><span class="rnum">%s</span><div><b>Round %s: %s reps</b>'
        '<span>%s</span></div></li>' % (r["n"], r["n"], r["reps"], r["desc"])
        for r in GD.ROUNDS)

    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<style>%(css)s</style>
</head>
<body>
<div class="sheet">
  <div class="title">
    <h1>%(title)s</h1>
    <p>Form Guide for 12-15 lb (5-7 kg) Single Dumbbell Training</p>
  </div>

  <div class="rounds-wrap">
    <div class="rounds">
      <h2>Circuit Rounds Strategy: Perform 3 Rounds Total</h2>
      <ol>%(rounds)s</ol>
    </div>
  </div>

  <div class="grid">%(cards)s</div>

  <div class="coach">
    <h2>Coach's Progression &amp; Failure Tips</h2>
    <p><b>How to do rounds:</b> Complete exercises 1 through 7 in order. Rest 45-75 seconds
      between moves. Rest 2 minutes between rounds. Complete 3 rounds total.</p>
    <p><b>What is technical failure?</b> The exact rep where you cannot lift the dumbbell fully
      without swinging, cheating, or losing form. Stop immediately when form breaks!</p>
    <p><b>Form tips &amp; chest care:</b> 3 s lowering phase on all moves | 1 s squeeze at peak |
      Floor fly isolates chest without exhausting triceps or overloading shoulders.</p>
    <p class="tagline">Only one dumbbell? Do the weaker arm first, then match that rep count.</p>
  </div>
</div>
</body>
</html>
""" % dict(title=GD.TITLE, css=POSTER_CSS, rounds=rounds, cards="".join(cards))


def main():
    os.makedirs(OUT, exist_ok=True)
    write_manifest()
    write_icons()
    with open(os.path.join(OUT, "popup.html"), "w") as f:
        f.write(popup_html())
    with open(os.path.join(OUT, "popup.js"), "w") as f:
        f.write(POPUP_JS.lstrip("\n"))
    with open(os.path.join(OUT, "guide.html"), "w") as f:
        f.write(guide_html())
    for n in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, n)
        print("%-14s %6.1f KB" % (n, os.path.getsize(p) / 1024.0))


if __name__ == "__main__":
    main()
