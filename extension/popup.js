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
