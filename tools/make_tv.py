#!/usr/bin/env python3
"""Build Pulsewave TV, the app for LG webOS TVs (made for the LG C1, webOS 6).

    python3 tools/make_tv.py          (run from the repository root after changing index.html)

It reads index.html (which it never changes) and writes tv/app/index.html: the same visualizer, made to run
on the TV's older browser engine (Chrome 79), driven by the Magic Remote, with its own sound sources:
internet radio played by the app itself, your PC over Wi-Fi (tv/pulsewave-link.py) and the demos.
With the webOS CLI installed (npm install -g @webos-tools/cli) it also packages tv/dist/*.ipk.

Needs Node.js with esbuild (npm install -g esbuild, or it falls back to npx).
"""
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, "tv", "app")
page = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
page = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n', '', page)   # this copy changes the script, so the page's policy can't stay
page = re.sub(r'<link rel="(manifest|apple-touch-icon)"[^>]*>\n', '', page)   # the installable-app files live next to the website only
page = re.sub(r"/\* pwa \*/.*?/\* /pwa \*/\n", '', page, flags=re.S)


def swap(old, new, count=1):
    global page
    n = page.count(old)
    assert n == count, "index.html changed, update make_tv.py: %r (%d found)" % (old[:70], n)
    page = page.replace(old, new)


# ---------------------------------------------------------------- the page
swap("<title>Pulsewave — music visualizer</title>", "<title>Pulsewave TV</title>")
i = page.index('    <div class="sources">')
j = page.index('    <p class="sp-link">')
page = page[:i] + """    <div class="sources tvsrc">
      <button data-tv="radio"><b>Radio</b><small>Electronic, chill and ambient stations, played right here. No other device needed.</small></button>
      <button data-tv="link"><b>My PC over Wi-Fi</b><small>Music from your PC (Spotify, YouTube, anything). Run pulsewave-link.py on the PC first.</small></button>
      <div class="btn demo"><b>Play a demo</b><small>Built-in tracks, to try it out.</small>
        <span class="row"><button data-src="demo" data-style="electro">Electronic</button><button data-src="demo" data-style="techno">Techno</button><button data-src="demo" data-style="indie">Indie</button><button data-src="demo" data-style="hiphop">Hip-hop</button><button data-src="demo" data-style="ambient">Ambient</button><button data-src="demo" data-style="mix">Mix of all 5</button></span>
      </div>
      <input id="file" type="file" hidden>
    </div>
    <div id="tvRadio" class="tvpanel" hidden>
      <h2>Radio</h2>
      <p class="note">Stations from SomaFM, listener-supported radio from San Francisco (somafm.com).</p>
      <div id="tvStations" class="tvgrid"></div>
      <button data-tv="back">Back</button>
    </div>
    <div id="tvLink" class="tvpanel" hidden>
      <h2>My PC over Wi-Fi</h2>
      <p class="note">On your PC, run <b>pulsewave-link.py</b> and press “Share my PC’s sound” on the page it opens. It shows an address like 192.168.1.23 and a 4-digit code. Type both here (the TV remembers them):</p>
      <div class="row2"><input id="tvAddr" type="text" inputmode="decimal" placeholder="192.168.1.23" autocomplete="off" spellcheck="false" aria-label="Your PC's address"><input id="tvCode" type="text" inputmode="numeric" maxlength="4" placeholder="Code" autocomplete="off" spellcheck="false" aria-label="The code shown on your PC"><button id="tvConnect" class="primary">Connect</button></div>
      <p id="tvLinkMsg" class="note"></p>
      <button data-tv="back">Back</button>
    </div>
""" + page[j:]
swap("""  <div class="keys">Space play · ←→ visual · ↑↓ colours · WASD turn 3D · M mute · A auto · W weather · U study · C category · 1–0 visual · L legend · K labels · I song · Y lyrics · G tuning · F fullscreen · H hide</div>""",
     """  <div class="keys">◀▶ visual · ▲▼ colours · OK controls · BACK hide · CH▲▼ category · red Auto · green colours · yellow background · blue lyrics · ▶❚❚ play</div>""")

# ---------------------------------------------------------------- styles for the TV
TV_CSS = r"""
  /* ---------- TV (webOS) */
  body.tv .sp-link, body.tv .tips, body.tv #recBtn, body.tv #fsBtn, body.tv #spBtn, body.tv #spState, body.tv #stMusic, body.tv .npLike,
  body.tv #backBtn + h1 + .sub { display: none !important; }
  body.tv .sources { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  body.tv .sources .demo { grid-column: 1 / -1; }
  body.tv .tvpanel { max-width: 760px; margin: 0 auto; text-align: left; display: grid; justify-items: start; }
  body.tv .tvpanel > * { margin: 6px 0; }
  body.tv .tvpanel h2 { margin: 0 0 4px; font-size: 26px; }
  body.tv .tvgrid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 10px; width: 100%; }
  body.tv .tvgrid button { display: flex; align-items: center; text-align: left; border-radius: 14px; padding: 8px 12px 8px 8px; white-space: normal; background: var(--glass); }
  body.tv .tvgrid img { width: 48px; height: 48px; border-radius: 8px; margin-right: 10px; flex: none; object-fit: cover; background: rgba(255,255,255,.06); }
  body.tv .tvgrid b { display: block; font-size: 15px; } body.tv .tvgrid small { color: var(--dim); font-size: 12px; }
  body.tv #tvLink .row2 { width: 100%; } body.tv #tvAddr { font-size: 20px; } body.tv #tvCode { font-size: 20px; width: 110px; flex: none; letter-spacing: .15em; text-align: center; }
  /* the remote's focus: clear from across the room (pointer users don't see it) */
  body.tv button:focus, body.tv input:focus, body.tv select:focus, body.tv label.btn:focus-within { outline: 3px solid #fff; outline-offset: 3px; box-shadow: 0 0 0 7px rgba(185,166,255,.55); }
  body.tv:not(.tv-keys) button:focus { outline: none; box-shadow: none; }
  body.tv.tv-keys .mpSide li:focus { outline: 2px solid #1d5fbf; outline-offset: -2px; background: #dbe8f8; }
  body.tv.tv-keys .chips button:focus { outline: none; box-shadow: inset 0 0 0 3px #fff, 0 0 14px rgba(185,166,255,.7); }
  /* older engine: no gap in flex rows, so the items get margins instead */
  body.tv #hud .bar > *, body.tv .tgs > *, body.tv .row2 > *, body.tv .st-row > *, body.tv .st-opts > *, body.tv .pctl > *, body.tv .mpCtl > *, body.tv .mpTop > *,
  body.tv .sources .demo .row > *, body.tv #splashGenres > *, body.tv .npx > *, body.tv .custom > *, body.tv #tip div > *, body.tv .dlg-row > *, body.tv .ph > *,
  body.tv .mrow > *, body.tv #stStrip > *, body.tv .ssCfg > *, body.tv .mb > * { margin: 3px; }
  body.tv #brand > * { margin: 0 4px; }
  body.tv .mpArt { height: 0; padding-top: 100%; }
  body.tv #mpNote { position: absolute; top: 0; right: 0; bottom: 0; left: 0; display: grid; place-items: center; }
"""
swap("</style>", TV_CSS + "</style>")


def css_split(v):                                  # "max(10px, 2.5vmin) 0" -> ["max(10px, 2.5vmin)", "0"]
    out, depth, cur = [], 0, ""
    for ch in v.strip():
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == " " and depth == 0:
            if cur:
                out.append(cur)
            cur = ""
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def inset_long(m):                                 # inset (Chrome 87) -> top / right / bottom / left
    v = css_split(m.group(1))
    t, r, b, l = (v * 4)[:4] if len(v) == 1 else (v[0], v[1], v[0], v[1]) if len(v) == 2 else (v[0], v[1], v[2], v[1]) if len(v) == 3 else v[:4]
    return "top: %s; right: %s; bottom: %s; left: %s;" % (t, r, b, l)


css_end = page.index("</style>")
page = re.sub(r"\binset:\s*([^;]+);", inset_long, page[:css_end]) + page[css_end:]

# ---------------------------------------------------------------- the script
swap("const TOUCH = matchMedia('(pointer: coarse)').matches;",
     """const TOUCH = matchMedia('(pointer: coarse)').matches;
const TV = true; document.body.classList.add('tv');
var TVQ = { scale: 1, sum: 0, n: 0, last: 0, since: 0 };       // render scale, lowered if the TV can't keep up
if (!Element.prototype.replaceChildren) Element.prototype.replaceChildren = function (...n) { this.textContent = ''; this.append(...n); };""")
swap("  DPR = Math.min(window.devicePixelRatio || 1, TOUCH ? 1.5 : 2);", "  DPR = Math.min(window.devicePixelRatio || 1, 1) * TVQ.scale;")
swap("    else if (kind === 'demo') startDemo(style);",
     "    else if (kind === 'demo') startDemo(style);\n    else if (kind === 'radio') startRadio(style);\n    else if (kind === 'link') startLink(style);")
swap("    document.body.classList.add('running');\n    keepAwake();", "    document.body.classList.add('running');\n    keepAwake(); tvStarted();")
swap("  if (!b || !POP_FOR[b.id] || !(TOUCH || MENU_BTNS.includes(b.id))) return;",
     "  if (!b || !POP_FOR[b.id] || !(TOUCH || TVK.keys || MENU_BTNS.includes(b.id))) return;")
swap("  if (TOUCH && !$('#' + POP_FOR[b.id]).hidden) closePops(); else showPop(POP_FOR[b.id]);",
     "  if ((TOUCH || TVK.keys) && !$('#' + POP_FOR[b.id]).hidden) closePops(); else { showPop(POP_FOR[b.id]); if (TVK.keys) tvFocusFirst('#' + POP_FOR[b.id]); }")
swap("performance.now() - R.lastMove > 5000 && !(!TOUCH && $('#hud').matches(':hover'))",
     "performance.now() - R.lastMove > (TVK.keys && document.activeElement && document.activeElement.closest && document.activeElement.closest('#hud') ? 9000 : 5000) && !(!TOUCH && $('#hud').matches(':hover'))")
i = page.index("const TIPS = [")
j = page.index("];", i) + 2
page = page[:i] + """const TIPS = [[3, 'ok', 'Press OK to show the controls, BACK to hide them.'],
  [30, 'arrows', '◀ ▶ change the visual, ▲ ▼ change the colours.'],
  [70, 'keys', 'Red: Auto · green: colours · yellow: background · blue: lyrics · CH ▲▼: category.']];""" + page[j:]

TV_JS = r"""/* ================================================================ TV (webOS) */
// Pulsewave TV only (tools/make_tv.py): radio played by the app, your PC over Wi-Fi, and the Magic Remote.

// ---- radio: SomaFM streams allow web players to read their sound, so the app can play and analyse them
const RADIO = [['beatblender', 'Beat Blender', 'Deep house and downtempo'], ['thetrip', 'The Trip', 'Progressive house and trance'],
  ['defcon', 'DEF CON Radio', 'Electronic music for hacking'], ['spacestation', 'Space Station Soma', 'Spaced-out ambient and mid-tempo electronica'],
  ['groovesalad', 'Groove Salad', 'Ambient beats and grooves'], ['fluid', 'Fluid', 'Instrumental hip-hop and future soul'],
  ['lush', 'Lush', 'Mellow vocals with an electronic touch'], ['dubstep', 'Dub Step Beyond', 'Dubstep, dub and deep bass'],
  ['cliqhop', 'cliqhop idm', 'Blips, beeps and intelligent dance music'], ['vaporwaves', 'Vaporwaves', 'Vaporwave and future funk'],
  ['deepspaceone', 'Deep Space One', 'Deep ambient electronic'], ['dronezone', 'Drone Zone', 'Atmospheric ambient, for studying']];
const RD = { i: 0, timer: 0, logos: {}, key: '' };
for (const [id] of RADIO) RD.logos[id] = `https://somafm.com/logos/256/${id}256.${id === 'thetrip' || id === 'fluid' ? 'jpg' : 'png'}`;
function renderStations() {
  $('#tvStations').innerHTML = RADIO.map(([id, name, desc]) => `<button data-station="${id}"><img src="${esc(RD.logos[id])}" alt=""><span><b>${esc(name)}</b><small>${esc(desc)}</small></span></button>`).join('');
}
$('#tvStations').addEventListener('error', e => { if (e.target.tagName === 'IMG') e.target.style.visibility = 'hidden'; }, true);   // no inline handlers: the page's policy forbids them
renderStations();
// the media player look lists these stations too (in place of web streams the TV can't visualise)
$('#mpRadio').innerHTML = RADIO.map(([id, name, desc]) => `<li data-soma="${id}" title="${esc(desc)}">${esc(name)}</li>`).join('');
$('#mpRadio').addEventListener('click', e => { const li = e.target.closest('[data-soma]'); if (li) startSource('radio', null, li.dataset.soma); });
const RADIO_PLAYER = {
  kind: 'radio', local: true,
  toggle() { audioEl.paused ? audioEl.play().catch(() => {}) : audioEl.pause(); },
  next() { playStation(RD.i + 1); }, prev() { playStation(RD.i - 1); },
  playing: () => !audioEl.paused, pos: () => null, dur: () => null,
};
function startRadio(id) {
  teardown();
  if (!elNode) elNode = actx.createMediaElementSource(audioEl);
  audioEl.loop = false; audioEl.crossOrigin = 'anonymous';
  elNode.connect(analyser); elNode.connect(R.outGain);
  R.player = RADIO_PLAYER;
  playStation(Math.max(0, RADIO.findIndex(r => r[0] === id)));
  stopCurrent = () => { clearInterval(RD.timer); audioEl.pause(); audioEl.removeAttribute('src'); audioEl.load(); elNode.disconnect(); };
}
function playStation(i) {
  RD.i = (i + RADIO.length) % RADIO.length; RD.key = '';
  const [id, name, desc] = RADIO[RD.i];
  audioEl.src = `https://ice2.somafm.com/${id}-128-mp3`;
  audioEl.play().catch(() => toast('The station didn’t start. Try it again, or another one.'));
  setSrcLabel('Radio · ' + name);
  setNowPlaying({ title: name, artist: '', album: desc, cover: RD.logos[id] || null, source: 'radio' });   // no artist: no lyrics search for the station itself
  clearInterval(RD.timer); pollSong(); RD.timer = setInterval(pollSong, 30000);
}
async function pollSong() {                                  // the song on air, for the song card, lyrics and Auto
  const [id, name] = RADIO[RD.i];
  try {
    const j = await (await fetch(`https://somafm.com/songs/${id}.json`)).json(), s = j.songs && j.songs[0];
    if (!s || RADIO[RD.i][0] !== id || R.player !== RADIO_PLAYER) return;
    const key = s.artist + '|' + s.title;
    if (key !== RD.key) { RD.key = key; setNowPlaying({ title: s.title, artist: s.artist, album: s.album || name, cover: RD.logos[id] || null, source: 'radio' }); }
  } catch (e) {}
}

// ---- your PC over Wi-Fi: pulsewave-link.py sends the PC's spectrum and waveform; the app analyses them as if it heard them
const LINK = { f: new Uint8Array(1024), w: new Uint8Array(1024) };
const linkAnalyser = { fftSize: 2048, frequencyBinCount: 1024,
  getByteFrequencyData(a) { const r = actx.sampleRate / 48000; for (let i = 0; i < a.length; i++) a[i] = LINK.f[Math.min(1023, Math.round(i * r))]; },   // the PC analyses at 48 kHz
  getByteTimeDomainData(a) { for (let i = 0; i < a.length; i++) a[i] = LINK.w[i >> 1]; } };
const ADDR_KEY = 'pulsewave.tvaddr', CODE_KEY = 'pulsewave.tvcode';
function startLink(addr) {
  addr = (addr || '').trim().replace(/^ws:\/\//, '').replace(/\/.*$/, '');
  if (!addr) throw new Error('Type your PC’s address first.');
  if (!/:\d+$/.test(addr)) addr += ':8790';
  try { localStorage.setItem(ADDR_KEY, addr); } catch (e) {}
  teardown();
  const real = analyser;
  analyser = linkAnalyser; LINK.f.fill(0); LINK.w.fill(128);
  let opened = false, refused = '', code = '';
  try { code = localStorage.getItem(CODE_KEY) || ''; } catch (e) {}
  const ws = new WebSocket(`ws://${addr}/ws?role=tv&code=${encodeURIComponent(code)}`);   // the PC only answers with the right code
  ws.binaryType = 'arraybuffer';
  ws.onmessage = e => {
    if (typeof e.data === 'string') { try { const j = JSON.parse(e.data); if (j.err) refused = String(j.err); } catch (x) {} return; }   // status messages from the PC
    const d = new Uint8Array(e.data);
    if (d[0] === 1 && d.length >= 2049) { LINK.f.set(d.subarray(1, 1025)); LINK.w.set(d.subarray(1025, 2049)); LINK.at = performance.now(); }
  };
  ws.onopen = () => {
    opened = true; setSrcLabel('Your PC · ' + addr); LINK.at = 0;
    setTimeout(() => { if (stopCurrent === stop && !LINK.at) toast('Connected. Now press “Share my PC’s sound” on your PC.'); }, 2500);
  };
  ws.onclose = () => {
    if (stopCurrent !== stop) return;
    backToSplash(refused === 'code' ? 'Wrong code. Type the 4-digit code shown on your PC (in the black window and on the page).'
      : refused === 'wait' ? 'Too many wrong codes. Wait a minute, then try again with the code shown on your PC.'
      : refused === 'full' ? 'Too many TVs are connected to your PC already.'
      : opened ? 'Lost the connection to your PC. Is pulsewave-link.py still running?'
      : location.protocol === 'https:' ? 'The PC link works in the installed TV app, not in the TV’s web browser.'
      : `Couldn’t reach ${addr}. Check that pulsewave-link.py is running and that the PC and TV are on the same network.`);
  };
  setSrcLabel('Connecting to ' + addr + '…');
  const stop = () => { stopCurrent = null; try { ws.close(); } catch (e) {} analyser = real; };
  stopCurrent = stop;
}

// ---- the start screen
function tvPanel(id) {
  $('.tvsrc').hidden = !!id; $('#tvRadio').hidden = id !== 'radio'; $('#tvLink').hidden = id !== 'link';
  if (id === 'link') { try { $('#tvAddr').value = localStorage.getItem(ADDR_KEY) || ''; $('#tvCode').value = localStorage.getItem(CODE_KEY) || ''; } catch (e) {} $('#tvLinkMsg').textContent = ''; }
  setMsg('');
  setTimeout(() => { const f = id === 'radio' ? $('#tvStations button') : id === 'link' ? $('#tvAddr') : $('.tvsrc button'); if (f) f.focus(); }, 30);
}
$('#splash').addEventListener('click', e => {
  const t = e.target.closest('[data-tv]'), st = e.target.closest('[data-station]');
  if (t) tvPanel(t.dataset.tv === 'back' ? null : t.dataset.tv);
  else if (st) { tvPanel(null); startSource('radio', null, st.dataset.station); }
});
$('#tvConnect').addEventListener('click', () => {
  const v = $('#tvAddr').value, c = $('#tvCode').value.replace(/\D/g, '').slice(0, 4);
  if (c.length !== 4) { $('#tvLinkMsg').textContent = 'Type the 4-digit code shown on your PC.'; $('#tvCode').focus(); return; }
  try { localStorage.setItem(CODE_KEY, c); } catch (e) {}
  tvPanel(null); startSource('link', null, v);
});
$('#tvAddr').addEventListener('keydown', e => { if (e.keyCode === 13) { e.preventDefault(); $('#tvCode').focus(); } });
$('#tvCode').addEventListener('keydown', e => { if (e.keyCode === 13) { e.preventDefault(); $('#tvConnect').click(); } });
setTimeout(() => { const f = $('.tvsrc button'); if (f && $('#splash').classList.contains('gone') === false) f.focus(); }, 300);

// ---- keep the TV from dimming: a tiny silent video counts as playback
function tvStarted() {                                       // the start screen goes away: so does its focus
  const a = document.activeElement;
  if (a && a.closest && a.closest('#splash')) a.blur();
  tvKeepAwake();
}
let tvAwake = false;
function tvKeepAwake() {
  if (tvAwake) return; tvAwake = true;
  try {
    const c = document.createElement('canvas'), v = document.createElement('video'), g = c.getContext('2d');
    c.width = c.height = 2; v.muted = true; v.loop = true; v.setAttribute('playsinline', '');
    v.style.cssText = 'position:fixed;left:0;top:0;width:2px;height:2px;opacity:0;pointer-events:none';
    v.srcObject = c.captureStream(1); document.body.appendChild(v); v.play().catch(() => {});
    setInterval(() => { g.fillStyle = Math.random() < 0.5 ? '#000' : '#010101'; g.fillRect(0, 0, 2, 2); }, 1000);
  } catch (e) {}
}

// ---- smoothness: TVs have slow graphics, so if frames take too long the visuals are drawn at a lower resolution
(function tvPace(t) {
  const dt = t - TVQ.last; TVQ.last = t;
  if (R.running && !document.hidden && dt > 0 && dt < 250) {
    if (!TVQ.since) TVQ.since = t;
    if (t - TVQ.since > 3000) { TVQ.sum += dt; TVQ.n++; }
    if (TVQ.n >= 150) {
      const avg = TVQ.sum / TVQ.n; TVQ.sum = TVQ.n = 0;
      if (avg > 24 && TVQ.scale > 0.5) { TVQ.scale = Math.max(0.5, TVQ.scale - 0.25); resize(); }
    }
  } else if (!R.running) TVQ.since = 0;
  requestAnimationFrame(tvPace);
})(0);

window.__pulsewaveTV = { LINK, RD, TVQ, linkAnalyser, isLinked: () => analyser === linkAnalyser, openSource, playStation };   // for tests

// ---- the Magic Remote
const TVK = { keys: false, backAt: 0 };
const TV_KEYS = { 461: 'back', 27: 'back', 13: 'ok', 403: 'red', 404: 'green', 405: 'yellow', 406: 'blue', 415: 'play', 19: 'pause', 413: 'stop',
  417: 'ff', 412: 'rw', 33: 'chup', 34: 'chdown', 37: 'left', 38: 'up', 39: 'right', 40: 'down' };
addEventListener('mousemove', () => { if (TVK.keys) { TVK.keys = false; document.body.classList.remove('tv-keys'); } }, true);
function tvScroller(el) {                                      // the row it scrolls in, if any (the visuals row does)
  for (let p = el.parentElement, n = 0; p && n < 3; p = p.parentElement, n++) { const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden') return p; }
  return null;
}
function tvCandidates() {
  const roots = !$('#spDlg').hidden ? [$('#spDlg')] : !$('#splash').classList.contains('gone') ? [$('#splash')]
    : [$('#hud'), $('#study'), $('#tip'), $('#mp')].filter(r => r && !r.hidden && !r.classList.contains('hidden'));
  const out = [];
  for (const r of roots) for (const el of r.querySelectorAll('button, input, select, li[data-mpv], li[data-soma]')) {
    if (el.disabled || el.matches('.x, .pin, .ssx, [type=file], [hidden]') || el.closest('[hidden]')) continue;
    const b = el.getBoundingClientRect();
    if (b.width < 2 || b.height < 2 || b.bottom < 0 || b.top > innerHeight) continue;
    const sc = tvScroller(el), cr = sc && sc.getBoundingClientRect();
    const seen = !(cr ? (b.right <= cr.left + 2 || b.left >= cr.right - 2) : (b.right <= 0 || b.left >= innerWidth));
    out.push({ el, b, sc, seen, x: b.left + b.width / 2, y: b.top + b.height / 2 });
  }
  return out;
}
function tvFocus(el) { if (el.tagName === 'LI' && !el.hasAttribute('tabindex')) el.tabIndex = -1; el.focus(); }   // list rows can take the focus too
function tvMove(dir) {
  const a = document.activeElement, list = tvCandidates();
  if (!list.length) return;
  const cur = list.find(c => c.el === a);
  if (!cur) { tvFocus((list.find(c => c.seen) || list[0]).el); return; }
  let best = null;
  if (dir === 'left' || dir === 'right') {
    const s = dir === 'right' ? 1 : -1;
    // the same row first (overlapping vertically), even scrolled out of view inside the same scrolling row
    const row = list.filter(c => c !== cur && (c.x - cur.x) * s > 2 && c.b.top < cur.b.bottom - 4 && c.b.bottom > cur.b.top + 4 && (c.seen || (c.sc && c.sc === cur.sc)));
    for (const c of row) if (!best || Math.abs(c.x - cur.x) < Math.abs(best.x - cur.x)) best = c;
  } else {
    const s = dir === 'down' ? 1 : -1;
    const ahead = list.filter(c => c !== cur && c.seen && (c.y - cur.y) * s > Math.min(cur.b.height, c.b.height) * 0.5);
    if (ahead.length) {
      const near = Math.min(...ahead.map(c => (c.y - cur.y) * s));            // the next row
      for (const c of ahead) if ((c.y - cur.y) * s < near + 14 && (!best || Math.abs(c.x - cur.x) < Math.abs(best.x - cur.x))) best = c;
    }
  }
  if (best) { tvFocus(best.el); best.el.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
}
function tvFocusFirst(sel) {
  setTimeout(() => {
    const shown = el => { if (!el) return false; const b = el.getBoundingClientRect(); return b.width > 1 && b.height > 1; };
    const root = sel && $(sel);
    let el = root ? root.querySelector('button:not([disabled]), input:not([type=file])') : null;
    if (!shown(el)) el = [$('#modes button.on'), $('#mpVis li.on'), $('#mp .mpPlay'), $('#adaptBtn')].find(shown);
    if (!el) { const c = tvCandidates().find(c => c.seen); el = c && c.el; }
    if (el) { tvFocus(el); el.scrollIntoView({ block: 'nearest', inline: 'center' }); }
  }, 40);
}
function tvBack() {
  const now = performance.now(), splash = !$('#splash').classList.contains('gone');
  if (!$('#spDlg').hidden) { $('#spDlg').hidden = true; return; }
  if (splash && $$('.tvpanel').some(p => !p.hidden)) { tvPanel(null); return; }
  if (closePops()) { tvFocusFirst(); return; }
  if (S.study.on && R.studyCards) { hideStudyCards(); return; }
  if (splash && !$('#backBtn').hidden) { closeSource(); return; }
  if (!splash && R.running && !$('#hud').classList.contains('hidden')) { if (document.activeElement) document.activeElement.blur(); goIdle(); return; }
  if (now - TVK.backAt < 2500) { window.close(); return; }
  TVK.backAt = now; toast('Press BACK again to leave Pulsewave.');
}
addEventListener('keydown', e => {
  const k = TV_KEYS[e.keyCode];
  if (!k) return;
  const a = document.activeElement, typing = a && a.tagName === 'INPUT' && a.type !== 'range';
  if (typing && (k === 'left' || k === 'right')) return;                       // moving the cursor in a text box
  const first = !TVK.keys;
  TVK.keys = true; document.body.classList.add('tv-keys');
  R.lastMove = performance.now();
  const splash = !$('#splash').classList.contains('gone') || !$('#spDlg').hidden;
  const hud = R.running && !splash && !$('#hud').classList.contains('hidden');
  const inUi = a && a !== document.body && a.closest && a.closest('#hud, #study, #tip, #mp, .dlg');
  const stop = () => { e.preventDefault(); e.stopImmediatePropagation(); };
  if (k === 'back') { if (typing && e.keyCode !== 461) return; stop(); tvBack(); return; }
  if (k === 'up' || k === 'down' || k === 'left' || k === 'right') {
    if (splash || (inUi && (hud || a.closest('#study, #tip, #mp, .dlg')))) {
      if (a && a.type === 'range' && (k === 'left' || k === 'right')) { e.stopImmediatePropagation(); return; }   // the slider moves itself
      stop();
      if (first && a && a !== document.body) return;                             // the first press only shows where the focus is
      tvMove(k); return;
    }
    if (inUi && a.blur) a.blur();                                              // controls hidden: arrows change visuals and colours
    if (!R.running || splash) return;
    stop();
    if (k === 'left') stepMode(-1); else if (k === 'right') stepMode(1); else cycleColours(k === 'up' ? 1 : -1);   // like the website: ◀▶ visual, ▲▼ colours
    return;
  }
  if (k === 'ok') {
    if (a && a.tagName === 'LI') { stop(); a.click(); return; }
    if (!splash && R.running && !(hud && inUi)) { stop(); wake(); tvFocusFirst(); }
    return;                                                                    // OK on a focused button presses it
  }
  stop();
  if (k === 'red') toggleAdapt();
  else if (k === 'green' || k === 'yellow' || k === 'blue') { const p = { green: 'popColours', yellow: 'popBg', blue: 'popLyrics' }[k]; wake(); showPop(p); tvFocusFirst('#' + p); }
  else if (k === 'play' || k === 'pause') togglePlay();
  else if (k === 'ff') { if (R.player) R.player.next(); }
  else if (k === 'rw') { if (R.player) R.player.prev(); }
  else if (k === 'chup' || k === 'chdown') { const gs = GENRES.filter(g => listFor(g.id).length), i = gs.findIndex(g => g.id === S.genre); setGenre(gs[(i + (k === 'chup' ? 1 : -1) + gs.length) % gs.length].id); toast(genre().name); }
  else if (k === 'stop' && R.running) openSource();
}, true);

"""
swap("// Buttons with options open a small menu when you hover them", TV_JS + "// Buttons with options open a small menu when you hover them")

# ---------------------------------------------------------------- old engine: compile the script down to what Chrome 79 understands
s0 = page.index("<script>") + len("<script>")
s1 = page.index("</script>", s0)
esb = os.environ.get("ESBUILD") or shutil.which("esbuild")
cmd = [esb] if esb else ["npx", "--yes", "esbuild"]
res = subprocess.run(cmd + ["--loader=js", "--target=chrome79", "--log-level=warning"], input=page[s0:s1], capture_output=True, text=True)
if res.returncode:
    sys.exit("esbuild failed:\n" + res.stderr)
page = page[:s0] + "\n" + res.stdout + page[s1:]

# its own Content Security Policy: only this script runs, and the page talks only to what the TV app uses
import base64
import hashlib
m = re.search(r"<script>(.*?)</script>", page, re.S)
digest = base64.b64encode(hashlib.sha256(m.group(1).encode("utf-8")).digest()).decode()
TV_POLICY = "; ".join([
    "default-src 'none'",
    "script-src 'sha256-%s'" % digest,
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: blob: https:",                       # station logos and album covers
    "media-src 'self' blob: data: https://ice1.somafm.com https://ice2.somafm.com https://ice4.somafm.com https://ice6.somafm.com",
    "connect-src https://somafm.com https://lrclib.net https://api.open-meteo.com https://geocoding-api.open-meteo.com https://nominatim.openstreetmap.org ws:",   # ws: your PC on the home network (it checks the code)
    "font-src 'self' data:",
    "frame-src 'none'",
    "object-src 'none'",
    "base-uri 'none'",
    "form-action 'none'",
])
page = page.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="%s">\n' % TV_POLICY, 1)
assert TV_POLICY in page, "could not add the TV page's policy"

os.makedirs(APP, exist_ok=True)
with open(os.path.join(APP, "index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(page)
print("wrote", os.path.join(APP, "index.html"), os.path.getsize(os.path.join(APP, "index.html")), "bytes")

# ---------------------------------------------------------------- the app's description and icons
VERSION = "1.4.0"
info = {
    "id": "com.pulsewave.tv", "version": VERSION, "vendor": "Pulsewave", "type": "web", "main": "index.html",
    "title": "Pulsewave", "icon": "icon.png", "largeIcon": "largeIcon.png", "splashBackground": "splash.png",
    "bgColor": "#05010d", "iconColor": "#05010d", "resolution": "1280x720", "disableBackHistoryAPI": True, "requiredACG": [],
}
with open(os.path.join(APP, "appinfo.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(info, f, indent=2)
    f.write("\n")


def draw_icon(size, path, wide=None):
    """Glowing silk lines on the night background: three bands, lows to highs."""
    import math
    from PIL import Image, ImageDraw, ImageFilter
    w, h = wide or (size, size)
    s = 4                                                    # supersampling
    W, H = w * s, h * s
    img = Image.new("RGB", (W, H), (7, 6, 13))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((W * .5 - H * .55, H * .5 - H * .55, W * .5 + H * .55, H * .5 + H * .55), fill=(38, 26, 70))
    img = Image.blend(img, glow.filter(ImageFilter.GaussianBlur(H * .25)), 0.9)
    lines = Image.new("RGB", (W, H), (0, 0, 0))
    ld = ImageDraw.Draw(lines)
    cols = [(255, 92, 170), (150, 120, 255), (90, 220, 255)]
    m = min(W, H)
    for k, col in enumerate(cols):
        for j in range(4):
            pts = []
            for i in range(161):
                x = W * (0.08 + 0.84 * i / 160)
                t = (x - W / 2) / (m * 0.42)
                env = math.exp(-t * t * 1.6)
                y = H / 2 + env * m * (0.2 - k * 0.05) * math.sin(t * (2.2 + k * 1.7) + j * 0.35 + k) + (j - 1.5) * m * 0.012
                pts.append((x, y))
            ld.line(pts, fill=tuple(int(c * (0.55 + j * 0.15)) for c in col), width=max(2, int(m * (0.012 if j == 3 else 0.006))))
    halo = lines.filter(ImageFilter.GaussianBlur(m * 0.02))
    from PIL import ImageChops
    img = ImageChops.add(img, halo)
    img = ImageChops.add(img, lines)
    img.resize((w, h), Image.LANCZOS).save(path)


try:
    from PIL import Image
    mark = os.path.join(ROOT, "icons", "maskable-512.png")    # the waveform logo (tools/make_icons.js), same as the website and the phone app
    if os.path.exists(mark):
        src = Image.open(mark).convert("RGB")
        src.resize((80, 80), Image.LANCZOS).save(os.path.join(APP, "icon.png"))
        src.resize((130, 130), Image.LANCZOS).save(os.path.join(APP, "largeIcon.png"))
        splash = Image.new("RGB", (1920, 1080), (5, 1, 13))
        big = src.resize((560, 560), Image.LANCZOS)
        splash.paste(big, ((1920 - 560) // 2, (1080 - 560) // 2))
        splash.save(os.path.join(APP, "splash.png"))
    else:
        draw_icon(80, os.path.join(APP, "icon.png"))
        draw_icon(130, os.path.join(APP, "largeIcon.png"))
        draw_icon(None, os.path.join(APP, "splash.png"), (1920, 1080))
except ImportError:
    print("Pillow not installed: icons not redrawn (pip install pillow)")

ares = shutil.which("ares-package")
if ares:
    dist = os.path.join(ROOT, "tv", "dist")
    os.makedirs(dist, exist_ok=True)
    r = subprocess.run([ares, APP, "-o", dist, "--no-minify"], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
else:
    print("ares-package not found: install the webOS CLI (npm install -g @webos-tools/cli) to build the .ipk")
