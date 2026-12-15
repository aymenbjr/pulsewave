# Pulsewave

An interactive music visualizer that runs in the browser. Ten visuals react to whatever you're playing. Lows, mids and highs each get their own colour. It's tuned for electronic music (kick detection, BPM, a big reaction when a drop lands) and has a softer visual made for indie.

## Run it

It's a single file with no dependencies and no build step.

```bash
python3 -m http.server 8000
# then open http://localhost:8000 in Chrome or Edge
```

You can also double-click `index.html`. Tab capture and microphone access are most reliable from `localhost` or `https`.

## Audio sources

| Source | Use it for |
| --- | --- |
| **Capture tab / system audio** | Spotify Web, YouTube, SoundCloud and other sites in a Chrome/Edge tab. Keep "Share tab audio" on. On Windows, choose *Entire screen* and turn on *Share system audio* to capture desktop apps. |
| **Microphone / line-in** | Speakers in the room, or a loopback device (BlackHole on macOS, VB-Cable on Windows) to capture desktop apps. |
| **Audio file** | Click to open a file, or drag one onto the page. |
| **Demo** | Two built-in generative tracks: electronic (126 BPM, with a breakdown and a drop) and indie (96 BPM, strummed guitars and live-style drums). Needs no setup. |

## On iPhone

iOS doesn't let any web page, or any ordinary app, record what another app such as Spotify or Apple Music is playing. Pulsewave offers these options instead:

- **Listen with the iPhone mic.** Play the music on a speaker, TV or laptop and keep the phone nearby. Bass-heavy electronic music works great. Playing from the iPhone's own speaker also works, but iOS may turn playback down while the mic is on. Headphones won't work.
- **Real output capture via a computer.** Turn on *AirPlay Receiver* on a Mac (System Settings → General → AirDrop & Handoff), AirPlay the iPhone's audio to it, then open Pulsewave on the Mac in Chrome and use *Capture tab / system audio* → *Entire screen* with system audio. Desktop Chrome on Windows can capture system audio the same way, but Windows needs extra software to receive AirPlay.
- **Files.** Open tracks or DJ mixes from the Files app. These play even when the silent switch is on (Safari 16.4+).

The iPhone needs the page served over **https** before it allows the microphone. Host the folder on GitHub Pages, Netlify or Cloudflare Pages, or anywhere else with https. Opening it from your computer's local network over plain http only gives you files and the demo. Tap Share → *Add to Home Screen* to run it fullscreen. The screen stays awake while it runs.

## Visuals

Each visual colours the **lows** (20–250 Hz), **mids** (250 Hz–4 kHz) and **highs** (4–16 kHz) differently. A live legend in the top-left corner shows which colour is which and how loud each band is right now.

| Key | Visual | How it shows the bands |
| --- | --- | --- |
| `1` | **Waves** | Layered strings: thick slow lows, medium mids, thin fast highs. Kicks pluck them. |
| `2` | **Silk** | Three ribbons of fine lines: the lows swell, the mids ripple and the highs shimmer. |
| `3` | **Pulse** | A centred line of mirrored bars: lows in the middle, highs out at the ends. |
| `4` | **Mirror** | A jagged wireframe spectrum with its reflection. |
| `5` | **Bars** | A classic analyser under a twinkling night sky, with Lows / Mids / Highs labels. |
| `6` | **Halo** | Radial bars around a dark disc: lows at the top, highs at the bottom. |
| `7` | **Orbit** | Circular strings that pulse on the kick. |
| `8` | **Sphere** | A rotating spiky globe of dots: lows on the equator, highs at the poles. |
| `9` | **Ridges** | A scrolling 3D landscape of the spectrum. |
| `0` | **Daydream** *(indie)* | Paper hills under a warm sun, with film grain. It follows vocals, guitars and snare (mid-range onsets) rather than the kick: the sun breathes with the mids and snares or strums flash a light leak. The back hills trace the highs, the middle hills the mids and the front hill the lows. It switches to a soft palette automatically. |

The mouse doesn't change the visuals. Moving it, or tapping on a phone, only shows the controls.

## Controls

- **Sensitivity:** how strongly everything reacts. Use the slider, `↑` `↓` or the mouse wheel.
- **Speed:** how fast things drift, rotate and scroll, from *still* (0) to 3×. Use the slider or `[` `]`. At 0 the visuals still react to the music but stop drifting.
- **Tuning** (`G`) opens a panel with:
  - separate sensitivity for **Lows**, **Mids** and **Highs**;
  - **smoothness**, which sets how quickly the visuals fall back after a hit;
  - switches for beat flashes, a new palette on every drop, trails, particles and the band legend.
- Your settings are saved in the browser.

| Key | Action |
| --- | --- |
| `P` / `←` `→` | Palette (Neon, Aurora, Cobalt, Ember, Sunset, Ice, Toxic, Film, Dusk) |
| `L` | Show or hide the band legend |
| `B` / `A` / `T` | Beat flashes / new palette on drops / trails |
| `F` | Fullscreen |
| `H` | Hide the controls |
| `Space` | Play or pause (file source) |
| `S` | Back to source selection |

BPM is estimated by autocorrelating onsets over the last ~8 seconds. The built-in demos are an electronic track at 126 BPM and an indie track at 96 BPM, and both read correctly.

Audio is analysed in your browser with the Web Audio API. Nothing is uploaded.
