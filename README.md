# Pulsewave

An interactive music visualizer that runs in the browser. Twenty visuals in genre categories (Electronic, Indie, Hip-hop, Rock, Ambient, Pop) react to whatever you're playing. Lows, mids and highs each get their own colour. Each genre changes how the visuals react: Electronic locks onto the kick, Indie follows vocals, guitars and snare.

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
| **Demo** | Built-in generative tracks: electronic (126 BPM, with a breakdown and a drop), indie (96 BPM, strummed guitars), hip-hop (90 BPM, 808s, swung hats) and ambient (pads and bells). **Mix of all 4** plays them in turn, 40 s each. Needs no setup. |

## On iPhone

iOS doesn't let any web page, or any ordinary app, record what another app such as Spotify or Apple Music is playing. Pulsewave offers these options instead:

- **Listen with the iPhone mic.** Play the music on a speaker, TV or laptop and keep the phone nearby. Bass-heavy electronic music works great. Playing from the iPhone's own speaker also works, but iOS may turn playback down while the mic is on. Headphones won't work.
- **Real output capture via a computer.** Turn on *AirPlay Receiver* on a Mac (System Settings → General → AirDrop & Handoff), AirPlay the iPhone's audio to it, then open Pulsewave on the Mac in Chrome and use *Capture tab / system audio* → *Entire screen* with system audio. Desktop Chrome on Windows can capture system audio the same way, but Windows needs extra software to receive AirPlay.
- **Files.** Open tracks or DJ mixes from the Files app. These play even when the silent switch is on (Safari 16.4+).

The iPhone needs the page served over **https** before it allows the microphone. Host the folder on GitHub Pages, Netlify or Cloudflare Pages, or anywhere else with https. Opening it from your computer's local network over plain http only gives you files and the demo. Tap Share → *Add to Home Screen* to run it fullscreen. The screen stays awake while it runs.

## Auto

Press **Auto** in the controls (or `A`, or **Auto-detect** on the start screen) and Pulsewave runs itself. It works out what kind of music is playing from:

- the tempo;
- whether the kick lands on every beat (four-on-the-floor);
- how punchy the sound is;
- how busy the snares and strums are;
- the balance of lows and mids.

It then:

- **picks the genre profile** (shown as "sounds like Electronic", for example) and a palette that suits it;
- **picks a visual** to match the energy of the moment. It moves to a calm visual in a breakdown, a big one when a drop lands, and something new roughly every 75 seconds, always on a beat;
- **keeps speed, sensitivity and smoothness suited to the song**: faster and more energetic songs move faster, the sensitivity keeps the visuals using about 60% of their range, and busy songs respond more crisply;
- **notices when the song changes**, after a short silence or a tempo change that lasts, and starts listening again.

The sliders move by themselves so you can see what Auto is doing. Change any setting yourself (genre, visual, palette or a slider) and Auto hands control back to you. Press Auto again to return it.

The guess is based on the sound, not on track information. On the built-in demos it identifies electronic, hip-hop, indie and ambient correctly. **Mix of all 4** plays them one after another so you can watch Auto follow along.

## Reset

**Reset** (in the controls, and **Reset all** in Tuning) puts sensitivity, speed, the band sliders, smoothness, the switches and the current genre's palette back to their defaults, and turns Auto off. An **Undo** button appears for a few seconds in case you didn't mean it. Your genre, visual and poster text stay as they are.

## Genres

Pick what you're listening to on the start screen, or in the top row of the controls (`C` cycles through them). Each genre has its own set of visuals and a default palette. It also changes how the visuals react:

| Genre | Reacts to | Default palette |
| --- | --- | --- |
| **All** | Both the kick and the snare / vocals | Neon |
| **Electronic** | The kick, with a fast and punchy response | Neon |
| **Indie** | Vocals, guitars and snare, with a gentle response | Film |
| **Hip-hop** | The 808s and the kick, snappy | Ember |
| **Rock** | Drums and guitars, with punchy mids | Sunset |
| **Ambient** | Everything, slowly and smoothly, with no hard flashes | Dusk |
| **Pop** | A balance of the beat and the vocals | Toxic |

The genre also tells the BPM estimate roughly what tempo to expect. Palette and visual are remembered separately for each genre.

## Visuals

Every visual colours the **lows** (20–250 Hz), **mids** (250 Hz–4 kHz) and **highs** (4–16 kHz) differently. The legend in the top-left corner shows which colour is which and how loud each band is.

### Indie

| Visual | What it does |
| --- | --- |
| **Daydream** | Paper hills under a warm sun. The sun breathes with the mids, snares and strums flash a light leak, and the hills trace lows, mids and highs. |
| **Vinyl** | A record spinning at 33⅓. The outer grooves glow with the lows and the inner grooves with the highs. Hits send ripples across the record, the strobe dots light up with the highs, and your text is on the label. |
| **Cassette** | A mixtape with spinning reels and tape that wobbles with the waveform. Three analog VU meters show **Lows / Mids / Highs**, and the REC light blinks on hits. |
| **Rain** | City lights through a rainy window, each light coloured by band. The highs bring more running drops and a drop brings lightning. |
| **Fireflies** | A meadow at night. Fireflies glow with their band (low, middle and high fliers), flash together on hits, and the grass sways with the mids. |
| **Murmuration** | A flock of starlings at dusk. The mids pull the flock together, hits send a shock wave through it, and the lows make the telephone wires hum. |
| **Marbling** | Japanese suminagashi. Every hit drops ink into water, pushing the older rings outward, and the mids stir the water. |
| **Bloom** | Sunflowers. The petals stretch with the mids, and the golden-angle seed head runs from lows at the centre to highs at the rim. Petals fall on hits. |
| **Lava lamp** | Warm wax blobs that rise and merge. Big blobs follow the lows, medium ones the mids and small ones the highs. |
| **Campfire** | Flames grow with the lows and flicker with the mids. The highs and every hit throw sparks. |
| **Riso poster** | A two-colour risograph gig poster made from your own text. Each letter stretches with its slice of the spectrum, the halftone sun swells with the mids, and every hit knocks the print out of register. |

Set the text used by Riso poster, Cassette and Vinyl in **Tuning → Poster / tape text**.

### Electronic and the rest

| Visual | How it shows the bands | Genres |
| --- | --- | --- |
| **Waves** | Layered strings: thick slow lows, medium mids, thin fast highs. Kicks pluck them. | Electronic, Rock, Pop |
| **Silk** | Three ribbons of fine lines: the lows swell, the mids ripple and the highs shimmer. | Electronic, Ambient |
| **Pulse** | Mirrored bars on a line: lows in the middle, highs at the ends. | Electronic, Hip-hop, Rock, Pop |
| **Mirror** | A jagged wireframe spectrum with its reflection. | Electronic, Rock |
| **Bars** | A classic analyser under a night sky, labelled Lows / Mids / Highs. | Electronic, Hip-hop, Rock, Pop |
| **Halo** | Radial bars around a dark disc: lows at the top, highs at the bottom. | Electronic, Hip-hop, Pop |
| **Orbit** | Circular strings that pulse on the kick. | Electronic, Ambient |
| **Sphere** | A rotating spiky globe: lows on the equator, highs at the poles. | Electronic, Pop |
| **Ridges** | A scrolling 3D landscape of the spectrum. | Electronic, Ambient |

Several indie visuals also appear under other genres: Vinyl, Cassette, Rain and Lava lamp suit lo-fi hip-hop, Campfire and the poster suit rock, and most of them suit ambient.

## Controls

- **Sensitivity:** how strongly everything reacts. Use the slider, `↑` `↓` or the mouse wheel.
- **Speed:** how fast things drift, rotate and scroll, from *still* (0) to 3×. Use the slider or `[` `]`. At 0 the visuals still react to the music but stop drifting.
- **Tuning** (`G`) opens a panel with:
  - a note on how the current genre reacts;
  - separate sensitivity for **Lows**, **Mids** and **Highs**;
  - **smoothness**, which sets how quickly the visuals fall back after a hit;
  - the text used by the poster, cassette and record label;
  - switches for beat flashes, a new palette on every drop (when Auto is off), trails, particles, the band legend and **Auto-change visual** (moves to the next visual in the genre every ~30 s, on a beat).
- Your settings are saved in the browser.

| Key | Action |
| --- | --- |
| `A` | Auto on/off |
| `C` / `Shift+C` | Next / previous genre |
| `1`–`9`, `0` / `N`, `,` | Pick a visual in the genre / next, previous |
| `P` / `←` `→` | Palette (Neon, Aurora, Cobalt, Ember, Sunset, Ice, Toxic, Film, Dusk, Lo-fi, Forest) |
| `V` | Auto-change visual |
| `L` | Show or hide the band legend |
| `B` / `T` | Beat flashes / trails |
| `F` | Fullscreen |
| `H` | Hide the controls |
| `Space` | Play or pause (file source) |
| `S` | Back to source selection |

BPM is estimated by autocorrelating onsets over the last ~8 seconds. The built-in demos are an electronic track at 126 BPM and an indie track at 96 BPM, and both read correctly.

Audio is analysed in your browser with the Web Audio API. Nothing is uploaded.
