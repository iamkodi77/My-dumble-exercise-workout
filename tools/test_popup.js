/* Behaviour test for the extension popup.
   Run:  node tools/test_popup.js      (needs `npm i jsdom` once)          */
const {JSDOM} = require('jsdom');
const fs = require('fs');

const path = require('path');
const EXT = path.join(__dirname, '..', 'extension');
let html = fs.readFileSync(path.join(EXT, 'popup.html'), 'utf8');
// jsdom does not fetch external scripts: inline popup.js the way the browser would
const js = fs.readFileSync(path.join(EXT, 'popup.js'), 'utf8');
html = html.replace('<script src="popup.js"></script>', () => '<script>\n'+js+'\n</script>');

// chrome.storage shim backed by a plain object
const store = {};
const chrome = {
  storage:{ local:{ get:(k,cb)=>{const o={}; if(store[k])o[k]=store[k]; cb(o);},
                     set:(o,cb)=>{Object.assign(store,o); if(cb)cb();} }},
  tabs:{ create:(o)=>{ console.log('  [tabs.create]', o.url); } },
  runtime:{ getURL:(p)=>p }
};

const dom = new JSDOM(html, {runScripts:'dangerously', pretendToBeVisual:true,
  beforeParse(w){
    w.chrome = chrome;
    w.AudioContext = class { constructor(){ this.destination={}; }
      createOscillator(){ return {type:'',frequency:{value:0},connect(){},start(){},stop(){}} }
      createGain(){ return {gain:{value:0},connect(){}} } close(){} };
  }});

const w = dom.window, d = w.document;
const $ = s => d.querySelector(s), $$ = s => Array.from(d.querySelectorAll(s));
const q = (s,r) => (r||d).querySelector(s);
const qa = (s,r) => Array.from((r||d).querySelectorAll(s));

function run(name, fn){ try { fn(); console.log('PASS  ' + name); }
  catch(e){ console.log('FAIL  ' + name + ' :: ' + e.message); process.exitCode = 1; } }
function assert(c,m){ if(!c) throw new Error(m); }

setTimeout(() => {
  console.log('--- structure ---');
  run('7 moves rendered', ()=> assert(qa('.move').length===7, 'got '+qa('.move').length));
  run('3 round buttons', ()=> assert(qa('.round').length===3, 'got '+qa('.round').length));
  run('every move has a figure svg', ()=> qa('.move').forEach(m=>
        assert(q('.fig svg', m) && q('.fig svg', m).getAttribute('viewBox'), 'missing fig')));
  run('every move has 3 cues', ()=> qa('.move').forEach(m=>
        assert(qa('.cue', m).length===3, 'cues='+qa('.cue',m).length)));
  run('no unreplaced template tokens', ()=> assert(!/\{[a-z_]+\}/.test(d.body.innerHTML),'token left'));
  run('timer starts disabled', ()=> assert($('#startBtn').disabled === true, 'should be disabled'));
  run('round 1 active by default', ()=>
        assert($('.round').getAttribute('aria-pressed')==='true','round1 not pressed'));

  console.log('--- interaction ---');
  run('accordion opens move 1', ()=>{
    q('.mv-head', qa('.move')[0]).dispatchEvent(new w.Event('click',{bubbles:true}));
    assert(qa('.move')[0].classList.contains('open'), 'not open');
  });

  run('marking a set done starts a 90s rest', ()=>{
    q('.markdone', qa('.move')[0]).dispatchEvent(new w.Event('click',{bubbles:true}));
    assert($('#time').textContent === '01:30', 'timer=' + $('#time').textContent);
    assert($('#tlabel').textContent.toLowerCase() === 'rest', 'label=' + $('#tlabel').textContent);
    assert(qa('.move')[0].classList.contains('done'), 'card not done');
  });

  run('round counter updates to 1/7', ()=>{
    assert(q('.round span').textContent === '1/7 done', 'got ' + q('.round span').textContent);
  });

  run('current move advances to #2', ()=>{
    assert(qa('.move')[1].classList.contains('current'), 'move 2 not current');
  });

  run('timer start/pause toggles', ()=>{
    $('#startBtn').dispatchEvent(new w.Event('click',{bubbles:true}));
    assert($('#startBtn').textContent === 'Pause', 'got ' + $('#startBtn').textContent);
    $('#startBtn').dispatchEvent(new w.Event('click',{bubbles:true}));
    assert($('#startBtn').textContent === 'Resume', 'got ' + $('#startBtn').textContent);
  });

  run('reset clears the timer', ()=>{
    $('#resetBtn').dispatchEvent(new w.Event('click',{bubbles:true}));
    assert($('#time').textContent === '00:00', 'got ' + $('#time').textContent);
  });

  run('rest 2 min button works', ()=>{
    $('#rest120').dispatchEvent(new w.Event('click',{bubbles:true}));
    assert($('#time').textContent === '02:00', 'got ' + $('#time').textContent);
  });

  run('switching round isolates ticks', ()=>{
    qa('.round')[2].dispatchEvent(new w.Event('click',{bubbles:true}));
    assert(qa('.round')[2].getAttribute('aria-pressed')==='true','r3 not active');
    assert(!qa('.move')[0].classList.contains('done'),'r3 inherited a tick');
  });

  run('state persisted to storage', ()=>{
    assert(store['odc-state-v2'], 'nothing saved');
    assert(store['odc-state-v2'].done['r1-0'] === true, 'r1 tick missing');
    assert(store['odc-state-v2'].round === 3, 'round not saved');
  });

  run('clear round wipes current round only', ()=>{
    $('#resetRound').dispatchEvent(new w.Event('click',{bubbles:true}));
    assert(!store['odc-state-v2'].done['r3-0'], 'r3 still ticked');
    assert(store['odc-state-v2'].done['r1-0'] === true, 'r1 tick was lost');
  });

  run('un-ticking a set does not start a timer', ()=>{
    qa('.round')[0].dispatchEvent(new w.Event('click',{bubbles:true}));
    $('#resetBtn').dispatchEvent(new w.Event('click',{bubbles:true}));
    q('.markdone', qa('.move')[0]).dispatchEvent(new w.Event('click',{bubbles:true}));
    assert($('#time').textContent === '00:00', 'timer should stay 0, got ' + $('#time').textContent);
  });

  run('guide link opens a tab', ()=>{
    $('#openGuide').dispatchEvent(new w.Event('click',{bubbles:true}));
  });

  console.log('exit code', process.exitCode || 0);
}, 60);
