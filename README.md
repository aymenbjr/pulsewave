# Pulsewave

An interactive music visualizer that runs in the browser. Glowing waves react to whatever you're playing, and it's tuned for electronic music: it detects kicks, estimates BPM, makes hi-hats sparkle and goes big when a drop lands.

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
| **Demo beat** | A built-in 126 BPM generative techno loop with a breakdown and a drop. Needs no setup. |

## Modes and controls

- **Waves** (`1`): layered strings. The bass sits in the centre and the highs at the edges. Moving the mouse pulls the waves toward the cursor and sends ripples along them. Clicking or dragging plucks them.
- **Orbit** (`2`): circular waves that pulse on the kick. The centre follows your cursor. Hold the button to pull the rings in.
- **Ridges** (`3`): a scrolling 3D spectrum landscape. The mouse moves the camera.

| Key | Action |
| --- | --- |
| `P` / `←` `→` | Change palette (Neon, Acid, Sunset, Ice, Infrared, Toxic) |
| `↑` `↓` / mouse wheel | Gain (sensitivity) |
| `A` | Change palette automatically on each drop |
| `B` | Turn beat flashes on or off |
| `T` | Turn motion trails on or off |
| `F` | Fullscreen |
| `H` | Hide controls |
| `Space` | Play or pause (file source) |
| `S` | Back to source selection |

Audio is analysed in your browser with the Web Audio API. Nothing is uploaded.
