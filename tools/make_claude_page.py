#!/usr/bin/env python3
"""Build build/pulsewave-claude.html: Pulsewave for a claude.ai link, which opens on any phone.

    python3 tools/make_claude_page.py     (run from the repository root after changing index.html)

claude.ai pages can't use the microphone, capture audio or reach other websites, so this copy hides
the mic, tab capture, Spotify, weather and lyrics, and keeps music files, the demos and everything
else. index.html itself is left as it is.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
page = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
page = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n', '', page)   # this copy changes the script, so the page's policy can't stay
page = re.sub(r"/\* frame-guard \*/.*?/\* /frame-guard \*/\n", '', page, flags=re.S)   # claude.ai shows pages in a frame
page = re.sub(r'<link rel="(manifest|apple-touch-icon)"[^>]*>\n', '', page)   # the installable-app files live next to the website only
page = re.sub(r"/\* pwa \*/.*?/\* /pwa \*/\n", '', page, flags=re.S)


def swap(old, new):
    global page
    assert page.count(old) == 1, "index.html changed, update make_claude_page.py: " + old[:60]
    page = page.replace(old, new)


SEARCH = ("Pulsewave is a music visualizer: glowing waves, ridges, bars and two dozen other scenes that move with "
          "a music file or a built-in demo track, split into lows, mids and highs. Pick a genre such as electronic, "
          "techno or indie, tune sensitivity and speed, or let Auto choose. It also has a study mode with a clock, "
          "timer and stopwatch. Like a media player's visualizer or a VJ tool.")
swap("<title>Pulsewave — music visualizer</title>",
     "<title>Pulsewave — music visualizer</title>\n<meta name=\"claude:search\" content=\"%s\">" % SEARCH)

swap("</style>", """  /* claude.ai link: no mic, capture or other websites */
  .hosted-only { display: none; }
  body.hosted .hosted-only { display: block; }
  body.hosted [data-src="mic"], body.hosted [data-src="tab"], body.hosted .sp-link, body.hosted .tips,
  body.hosted #spBtn, body.hosted #spState, body.hosted #wxBtn, body.hosted [data-key="showWx"],
  body.hosted [data-key="lyricsOn"], body.hosted [data-st="weatherW"], body.hosted .sl.txt:has(#city),
  body.hosted #lyBtn, body.hosted #lyStyles, body.hosted #lyrics, body.hosted #recBtn, body.hosted #mini, body.hosted #stMusic,
  body.hosted .npLike, body.hosted #popRec, body.hosted #popLyrics, body.hosted #popWx { display: none !important; }
  .hosted-note { max-width: 520px; margin: 0 auto 18px; font-size: 14px; line-height: 1.5; opacity: .75; }
</style>""")

swap('    <div class="sources">',
     '    <p class="hosted-only hosted-note">Open a track from the Files app or play a demo. claude.ai doesn’t let pages use the microphone, '
     'so to visualize music playing around you, run <b>pulsewave-iphone.py</b> on your computer and open the address it shows.</p>\n'
     '    <div class="sources">')

swap("const TOUCH = matchMedia('(pointer: coarse)').matches;",
     "const TOUCH = matchMedia('(pointer: coarse)').matches;\nconst HOSTED = true; document.body.classList.add('hosted');")
swap("  if (!['cover', 'weather', 'palette', 'custom'].includes(S.colorSrc)) S.colorSrc = 'cover';",
     "  if (!['cover', 'weather', 'palette', 'custom'].includes(S.colorSrc)) S.colorSrc = 'cover';\n"
     "S.weather = false; S.study.weatherW = false; if (S.colorSrc === 'weather') S.colorSrc = 'cover';")
swap("if (!spTok() && !R.spTip)", "if (!HOSTED && !spTok() && !R.spTip)")
swap("async function loadLyrics(np) {", "async function loadLyrics(np) {\n  if (HOSTED) return;")
swap("function spStart() {", "function spStart() {\n  if (HOSTED) return;")
swap("function openSpotify() {", "function openSpotify() {\n  if (HOSTED) { toast('Spotify works in the PC and iPhone versions (pulsewave.py, pulsewave-iphone.py), not in a claude.ai link.'); return; }")
swap("async function wxRefresh(force) {", "async function wxRefresh(force) {\n  if (HOSTED) return;")
swap("function toggleWeather() {", "function toggleWeather() {\n  if (HOSTED) { toast('Weather works in the PC and iPhone versions (pulsewave.py, pulsewave-iphone.py), not in a claude.ai link.'); return; }")

os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
out = os.path.join(ROOT, "build", "pulsewave-claude.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(page)
print("wrote", out, os.path.getsize(out), "bytes")
