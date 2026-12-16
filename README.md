# Pulsewave

An interactive music visualizer that runs in the browser. Thirty visuals in categories (Electronic, Techno, Indie, Hip-hop, Rock, Ambient, Pop, Calm, Retro and your Favourites) react to whatever you're playing. It shows the song with its cover and lyrics, takes its colours from the album art, can follow the weather, and has a study mode with a clock, timer and stopwatch. Lows, mids and highs each get their own colour. Each genre changes how the visuals react: Electronic locks onto the kick, Indie follows vocals, guitars and snare.

## Open it on the web

**https://aymenbjr.github.io/pulsewave/** is the whole app, served by GitHub Pages from this repository's `main` branch. Every push to `main` updates it within a minute or two. It works on an iPhone as well, microphone included, with no computer needed. In Safari, Share → *Add to Home Screen* opens it like an app. For Spotify, add that address as a Redirect URI in your Spotify app.

## Run it

**Easiest: `pulsewave.py`.** It's a single file with the whole page built in.

- **Windows:** double-click `pulsewave.py`. If it opens in a text editor instead, open a terminal in its folder and run `py pulsewave.py`, or `python pulsewave.py`.
- **macOS / Linux:** run `python3 pulsewave.py`.

It opens Pulsewave in your browser at **`http://127.0.0.1:8787/`**, which is also the Redirect URI to give Spotify. Leave its window open while you use Pulsewave. It only ever serves Pulsewave, never a list of files, and it won't share its port with another server. If 8787 is busy, for example because another Pulsewave window is open, it uses 8788 and tells you.

You can also open `index.html` directly. Audio files and the demos work that way, but the browser blocks the microphone, tab capture and Spotify on pages opened as a file. To serve it yourself instead, run `python3 -m http.server 8787 --bind 127.0.0.1` in the folder that contains `index.html`. If you see a list of files, that folder has no file named exactly `index.html`.

After changing `index.html`, rebuild the launchers with `python3 tools/make_launcher.py` (it writes `pulsewave.py` and `pulsewave-iphone.py`) and the claude.ai copy with `python3 tools/make_claude_page.py` (it writes `build/pulsewave-claude.html`).

## Audio sources

| Source | Use it for |
| --- | --- |
| **Capture tab / system audio** | Spotify Web, YouTube, SoundCloud and other sites in a Chrome/Edge tab. Keep "Share tab audio" on. On Windows, choose *Entire screen* and turn on *Share system audio* to capture desktop apps. |
| **Microphone / line-in** | Speakers in the room, or a loopback device (BlackHole on macOS, VB-Cable on Windows) to capture desktop apps. |
| **Audio file** | Click to open a file, or drag one onto the page. |
| **Demo** | Built-in generative tracks with their own generated covers: electronic (126 BPM, with a breakdown and a drop), techno (132 BPM), indie (96 BPM, strummed guitars), hip-hop (90 BPM, 808s, swung hats) and ambient (pads and bells). **Mix of all 5** plays them in turn, 40 s each. Needs no setup. |

## On iPhone

iOS doesn't let any web page, or any ordinary app, record what another app such as Spotify or Apple Music is playing. Pulsewave offers these options instead:

- **Listen with the iPhone mic.** Play the music on a speaker, TV or laptop and keep the phone nearby. Bass-heavy electronic music works great. Playing from the iPhone's own speaker also works, but iOS may turn playback down while the mic is on. Headphones won't work.
- **Real output capture via a computer.** Turn on *AirPlay Receiver* on a Mac (System Settings → General → AirDrop & Handoff), AirPlay the iPhone's audio to it, then open Pulsewave on the Mac in Chrome and use *Capture tab / system audio* → *Entire screen* with system audio. Desktop Chrome on Windows can capture system audio the same way, but Windows needs extra software to receive AirPlay.
- **Song info on iPhone.** Connect Spotify (served over https) and the iPhone shows the song, cover, lyrics and playback controls while the mic listens.
- **Files.** Open tracks or DJ mixes from the Files app. These play even when the silent switch is on (Safari 16.4+).

### Opening it on the iPhone

The iPhone only lets a page use its microphone when the page comes from an **https** address. The easiest way is the GitHub Pages link above: open it in Safari, tap *Listen with the iPhone mic* and allow the microphone. Two other ways:

**1. `pulsewave-iphone.py`: the full app, mic included.** Run it on your computer the same way as `pulsewave.py` (double-click it on Windows, or `py pulsewave-iphone.py`). It prints an address such as `https://192.168.1.23:8443/`. On an iPhone on the same Wi-Fi, type that address into Safari.

- Safari says the connection isn't private, because the computer made the https certificate itself rather than a certificate company. Tap *Show Details* → *visit this website* → *Visit Website*. You only do this once, because the certificate is kept in `~/.pulsewave` and reused. It's only remade if the computer's address on the Wi-Fi changes.
- Then tap *Listen with the iPhone mic* and allow the microphone.
- The first time, Windows may ask whether Python can use the network: tick *Private networks* and click *Allow*.
- The computer has to stay on with the window open. A guest Wi-Fi often stops devices from seeing each other, so use your normal network.
- It uses port 8443 (or the next free one), so it runs alongside `pulsewave.py` and doesn't change it.

**2. A claude.ai link: opens anywhere, files and demos only.** `tools/make_claude_page.py` builds a copy for claude.ai, which works without the computer. claude.ai doesn't let pages use the microphone or reach other websites, so that copy hides the mic, Spotify, weather and lyrics. It keeps music files, with their covers, plus the demos, every visual and study mode.

In Safari, Share → *Add to Home Screen* runs Pulsewave fullscreen. The screen stays awake while it runs.

## Now playing, cover colours and lyrics

- **Your own files:** Pulsewave reads the title, artist, album and cover art from MP3 (ID3), FLAC and M4A files. Pick several files, or drop them in, to get a playlist with previous and next.
- **Spotify (desktop or phone):** Tuning → **Spotify…** (or **Connect Spotify** on the start screen). It shows the song and cover, and you can play, pause, skip, seek and set the volume from Pulsewave. Spotify makes everyone register a free developer app first, and since February 2026 the Spotify account that owns that app needs **Premium**:
  1. At [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard), log in and click *Create app*. Any name and description will do.
  2. Under *Redirect URIs*, add the address Pulsewave shows you, exactly, then click *Add*. On the website that's `https://aymenbjr.github.io/pulsewave/`, with `pulsewave.py` it's `http://127.0.0.1:8787/`, and the iPhone launcher prints its own. Each address you use needs its own entry.
  3. Tick *Web API*, accept the terms and click *Save*.
  4. Copy the app's *Client ID* (32 letters and numbers, not the Client secret) into Pulsewave and press Connect.

  The app's owner can always sign in. Up to five other Spotify accounts can use it once their emails are added under *User Management* on the app's page. If something goes wrong, the Spotify window in Pulsewave says what and how to fix it, for example a Redirect URI that doesn't match, an account that isn't on the user list, or a sign-in that expired.

  Sign-in uses Spotify's PKCE flow straight from the page. There's no server, and the token stays in your browser. Spotify gives Pulsewave track information but no audio, so keep capturing the sound with **Capture tab / system audio** or the mic.
- **Cover colours (the default):** the visuals take a calm palette from the album art, built from its main hue with neighbouring hues kept close together, and fade gently to the new colours when the song changes. `P` cycles through *Cover colours → Weather colours → the fixed palettes*.
- **Lyrics:** synced lyrics come from [LRCLIB](https://lrclib.net), a free, open lyrics database, when it has the song. Turn them on or off with the **Lyrics** button (or `Y`). If there are none, Pulsewave says "No lyrics found for this song" instead of showing nothing. Pick a style under **Show → Lyrics style**:
  - **Subtitles:** two lines at the bottom.
  - **Karaoke:** a column in the middle with the current line large and the lines around it smaller.
  - **Behind the visuals:** big, soft words on the background layer, with the visual drawn over them.
  - **Top line:** one small line at the top.
- **Connected state:** once Spotify is connected, the start screen says *Connected to Spotify as (your name)* with a **Disconnect** link.

## Weather and time of day

Press **Weather** (`W`) and Pulsewave looks up the weather for your location, or for a city you type in Tuning, using [Open-Meteo](https://open-meteo.com), which needs no account. The town name comes from OpenStreetMap. Colours follow the sky (clear, cloudy, rain, snow, fog, storm) and the time of day (dawn, daytime, golden hour, dusk, night). It also picks a visual to match: Rain when it rains, Aurora or Fireflies on a clear night, Daydream at golden hour. With Auto on, those visuals are favoured, and rain or fog slows the motion a little. A small chip shows the temperature and the conditions.

## Study mode

Press **Study** (`U`). The visuals calm down and slow behind a study desk:

- a big **clock** (24-hour or 12-hour, with or without seconds) and the date;
- the **weather**, with an editable city or "Locate me";
- a **timer** with an editable name, presets (5, 15, 25 or 50 minutes) or any length you type, start, pause and reset, and a soft chime when it ends;
- a **stopwatch** with laps;
- a line for what you're working on.

While a timer or stopwatch runs, the study cards fade after 5 seconds without movement and fold into a slim strip at the top: clock, weather, timer and stopwatch in a row, so the visuals are the main thing again. Move the mouse (or tap) and the cards come back. The strip is pinned by default; unpin it to let it fade with everything else.

The timer keeps running when you close study mode, and still chimes and shows "Time's up" when it ends. Every part can be switched on or off, and everything is remembered.

## Player and volume

The controls have previous, play/pause, next and a volume slider. `Space` plays or pauses, `M` mutes, and `+` / `−` change the volume. They control your file playlist, the demos, or Spotify. The analyser listens before the volume control, so the visuals don't change when you turn it down. Click the progress bar on the song card to seek.

## Show and hide

After 5 seconds without moving the mouse (or touching the screen), the controls and everything on top of the visuals fade away, unless the pointer is on the controls. Moving the mouse brings them back.

- **Pin** (the small pin icon on hover) keeps an item on screen while everything else fades: the band legend, the song card, the weather chip and the study strip. The study strip is pinned by default.
- **×** hides an item for good. Bring it back from **Show**: the band legend (`L`), band labels inside visuals (`K`, off by default), the song card (`I`), lyrics (`Y`) and the weather chip.
- `H` hides the controls until you press it again.

## Auto

Press **Auto** in the controls (or `A`, or **Auto-detect** on the start screen) and Pulsewave picks for you. It **listens first, then decides once per song**:

1. **Listening (about 8–20 seconds):** it measures the tempo and waits until it holds steady, and works out the style from whether the kick lands on every beat, how punchy the drums are, how busy the snares and strums are, and how forward the vocals and guitars are. It only decides once its guess is clearly ahead and has held for a few seconds. The controls show "listening… 126 BPM".
2. **Deciding:** it picks the genre profile and a palette, then the single visual that best suits the song: its tempo range, the energy you feel (drums and a driving kick count more than loudness), a steady four-on-the-floor kick versus a melodic, vocal feel, and your favourites (starred visuals count double). It also sets the speed and smoothness. Hover the Auto label to see why, for example "126 BPM, steady kick, high energy".
3. **Holding:** the visual stays for the whole song. There's no jumping on drops, breakdowns or timers. Only the sensitivity keeps adjusting gently, so the visuals stay well scaled.
4. **Next song:** a new song starts the cycle again, and Auto picks a different look from the last one. It knows a song changed when the title changes (files, demos, Spotify), or after a silence or a lasting tempo change when there's no title.

Change any setting yourself (genre, visual, palette or a slider) and Auto hands control back to you. Press Auto again to return it.

On the built-in demos it identifies electronic, techno, hip-hop, indie and ambient correctly, and picks calm visuals for ambient. **Mix of all 5** plays them one after another so you can watch it work. The guess comes from the sound alone, so it can be wrong on real songs, especially rock and pop.

## Reset

**Reset** (in the controls, and **Reset all** in Tuning) puts sensitivity, speed, the band sliders, smoothness, the switches and the current genre's palette back to their defaults, and turns Auto off. An **Undo** button appears for a few seconds in case you didn't mean it. Your genre, visual and poster text stay as they are.

## Genres

Pick what you're listening to on the start screen, or in the top row of the controls (`C` cycles through them). Each genre has its own set of visuals and a default palette. It also changes how the visuals react:

| Genre | Reacts to | Default palette |
| --- | --- | --- |
| **All** | Both the kick and the snare / vocals | Neon |
| **Electronic** | The kick, with a fast and punchy response | Neon |
| **Techno** | A driving four-on-the-floor kick, dark and hypnotic | Mono |
| **Indie** | Vocals, guitars and snare, with a gentle response | Film |
| **Hip-hop** | The 808s and the kick, snappy | Ember |
| **Rock** | Drums and guitars, with punchy mids | Sunset |
| **Ambient** | Everything, slowly and smoothly, with no hard flashes | Dusk |
| **Pop** | A balance of the beat and the vocals | Toxic |
| **Calm** | Everything, slowly and smoothly, with no flashes or sparks | Dusk |
| **Retro** | Both the kick and the snare, with an early-2000s glossy skin on the controls | Y2K |
| **★ Favourites** | The visuals you starred | Neon |

The genre also tells the BPM estimate roughly what tempo to expect. Palette and visual are remembered separately for each genre.

**Favourites:** star the visual on screen with **☆** at the end of the visuals row (or `X`). Starred visuals show a ★ and are collected in **★ Favourites**, and Auto prefers them.

## Visuals

Every visual colours the **lows** (20–250 Hz), **mids** (250 Hz–4 kHz) and **highs** (4–16 kHz) differently. The legend in the top-left corner shows which colour is which and how loud each band is.

**Backgrounds:** a background layer sits behind the visuals, in the current colours. **Best match** (the default) picks one per visual: a nebula behind Waves and Silk, a night sky behind Halo, Orbit and Sphere, a horizon behind Ridges, Bars and Wireframe, and soft bokeh behind Pulse. Pick another in **Tuning → Background** (or cycle with `O`): Plain, Soft glow, Nebula, Night sky, Horizon, Bokeh or Retro grid. Choose **Plain** to turn it off. Visuals that paint a whole scene (Daydream, Rain, Vinyl, Tide…) cover it.

### Calm

Relaxing visuals that stay in the background, with no flashes or sparks: **Tide** (a moonlit sea, where the far waves follow the highs and the near ones the lows), **Breathe** (a soft orb of light on a slow 9-second breathing cycle), plus Silk, Contours, Aurora, Daydream, Rain, Fireflies, Murmuration, Marbling and Lava lamp.

### Retro

Early-2000s desktop media player style, with original visuals and a glossy, bubbly skin on the controls:

| Visual | What it does |
| --- | --- |
| **Plasma** | A kaleidoscopic plasma in cycling colours. The lows zoom in and the mids twist it. |
| **LED spectrum** | A classic segmented analyser in green, amber and red, with peak holds, under a glowing scope line of the waveform. |
| **Vortex** | A swirling feedback tunnel: each frame zooms and turns the last one around a ring drawn from the waveform. |
| **Monitor** | See below. |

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

### For Silk and Ridges fans

| Visual | What it does |
| --- | --- |
| **Flyover** | Fly low over a wireframe landscape made of the music. New sound appears on the horizon and rolls towards you, with the lows in the valley and the highs on the slopes. |
| **Contours** | A topographic map drawn with fine lines. The lows raise a hill in the centre, the mids send rings outward and the highs add texture. |
| **Aurora** | Soft curtains of light, one per band, with lows low and wide and highs high and thin. |

Ridges now reaches much further back and stays centred.

### Electronic and the rest

| Visual | How it shows the bands | Genres |
| --- | --- | --- |
| **Waves** | Layered strings: thick slow lows, medium mids, thin fast highs. Kicks pluck them. | Electronic, Rock, Pop |
| **Silk** | Three ribbons of fine lines: the lows swell, the mids ripple and the highs shimmer. | Electronic, Ambient |
| **Pulse** | A heart of light: the orb swells with the lows, every kick sends out a shockwave, a ring of mids lives around it and the highs shoot fine filaments outward. | Electronic, Techno, Hip-hop, Rock, Pop |
| **Wireframe** | A single jagged wireframe mountain of the spectrum (it used to be mirrored, as Mirror). | Electronic, Techno, Rock |
| **Bars** | Glowing glass columns on a reflective floor. They move on springs, and a light floats above each one and drifts down. | Electronic, Hip-hop, Rock, Pop |
| **Monitor** | A patient monitor crossed with a synth scope: a heartbeat trace that fires on every kick (lows), a smooth pulse wave (mids) and the raw waveform like an oscilloscope (highs), with BPM and levels in big digits. | Electronic, Techno, Retro |
| **Halo** | Radial bars around a dark disc: lows at the top, highs at the bottom. | Electronic, Hip-hop, Pop |
| **Orbit** | Circular strings that pulse on the kick. | Electronic, Ambient |
| **Sphere** | A rotating spiky globe: lows on the equator, highs at the poles. | Electronic, Pop |
| **Ridges** | A scrolling 3D landscape of the spectrum, reaching far back. | Electronic, Techno, Ambient |

Several indie visuals also appear under other genres: Vinyl, Cassette, Rain and Lava lamp suit lo-fi hip-hop, Campfire and the poster suit rock, and most of them suit ambient.

## Controls

- **Sensitivity:** how strongly everything reacts, from 0 to 2.5×. Use the slider or the mouse wheel.
- **Speed:** how fast things drift, rotate and scroll, from *still* (0) to 2.5×. Use the slider or `[` `]`. At 0 the visuals still react to the music but stop drifting.
- **Double-click** (or double-tap) either slider to put it back to 1×. A small tick marks 1× on both.
- **Tuning** (`G`) opens a panel with:
  - a note on how the current genre reacts;
  - separate sensitivity for **Lows**, **Mids** and **Highs**;
  - **smoothness**, which sets how quickly the visuals fall back after a hit;
  - the **background** behind the visuals;
  - the text used by the poster, cassette and record label;
  - switches for beat flashes, a new palette on every drop (when Auto is off), trails, particles, the band legend, **Auto-change visual** (moves to the next visual in the genre every ~30 s, on a beat) and **Cursor interaction**. With cursor interaction on, the waves lean towards the pointer, moving through Waves or Orbit plucks the strings, and clicks or drags send ripples and sparks in every visual. It's off by default.
- Your settings are saved in the browser.

| Key | Action |
| --- | --- |
| `Space` / `M` / `+` `−` | Play or pause / mute / volume |
| `↑` `↓` | Previous / next visual |
| `←` `→` / `P` | Colours: cover, weather, or a palette |
| `A` | Auto on/off |
| `W` / `U` | Weather / Study mode |
| `Y` / `I` / `K` | Lyrics / song card / band labels |
| `X` | Star or unstar the visual on screen |
| `O` | Next background |
| `C` / `Shift+C` | Next / previous category |
| `1`–`9`, `0` / `N`, `,` | Pick a visual in the category / next, previous |
| `V` | Auto-change visual |
| `L` | Show or hide the band legend |
| `B` / `T` | Beat flashes / trails |
| `F` | Fullscreen |
| `H` | Hide the controls |
| `S` | Back to source selection |

BPM is estimated by autocorrelating onsets over the last ~8 seconds. The built-in demos read correctly: electronic 126, techno 132, indie 96 and hip-hop 90 BPM.

Audio is analysed in your browser with the Web Audio API and is never uploaded. The only network requests are the optional ones above: song names go to LRCLIB for lyrics, your location or city goes to Open-Meteo and OpenStreetMap for the weather, and Spotify gets requests only once you've connected it.
