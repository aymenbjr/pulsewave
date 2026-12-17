# Pulsewave

An interactive music visualizer that runs in the browser. Over thirty visuals in categories (Electronic, Techno, Indie, Hip-hop, Rock, Ambient, Pop, Calm, Retro and your Favourites) react to whatever you're playing. It shows the song with its cover and lyrics, takes its colours from the album art, can follow the weather, and has a study mode with a clock, timer and stopwatch. Lows, mids and highs each get their own colour. Each genre changes how the visuals react: Electronic locks onto the kick, Indie follows vocals, guitars and snare.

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

### Headphones and AirPods

A microphone can't hear music playing in your ears, so the **mic** source doesn't work with AirPods or any headphones. On an iPhone, using the mic also switches the AirPods to their own microphone (call mode), which lowers the music quality. What works with headphones:

- **Computer:** **Capture tab / system audio**. It takes the sound before it reaches the headphones, so any headphones work. For desktop apps on Windows, choose *Entire screen* and turn on *Share system audio*.
- **iPhone:** **Open audio file** or the demos. Pulsewave plays the song itself and you listen in your AirPods.

If the mic is a headset's or hears almost nothing for 8 seconds, Pulsewave says so and suggests the way that works. When headphones connect or disconnect mid-song, it restarts its audio by itself.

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

## On an LG TV

`tv/` has **Pulsewave TV**, an app for LG webOS TVs (made for the LG C1), driven by the Magic Remote. A TV app can't hear the TV's own apps, so it plays internet radio itself (12 SomaFM electronic and chill stations), reacts to your PC's music over Wi-Fi with `tv/pulsewave-link.py`, or plays the demos. It installs free through LG's Developer Mode. [tv/README.md](tv/README.md) has the steps. Showing a computer or iPhone on the TV (HDMI, Win + K, AirPlay) also works with the normal app.

## Now playing, cover colours and lyrics

- **Your own files:** Pulsewave reads the title, artist, album and cover art from MP3 (ID3), FLAC and M4A files. Pick several files, or drop them in, to get a playlist with previous and next.
- **Spotify (desktop or phone):** Tuning → **Spotify…** (or **Connect Spotify** on the start screen). It shows the song and cover, and you can play, pause, skip, seek and set the volume from Pulsewave. Spotify makes everyone register a free developer app first, and since February 2026 the Spotify account that owns that app needs **Premium**:
  1. At [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard), log in and click *Create app*. Any name and description will do.
  2. Under *Redirect URIs*, add the address Pulsewave shows you, exactly, then click *Add*. On the website that's `https://aymenbjr.github.io/pulsewave/`, with `pulsewave.py` it's `http://127.0.0.1:8787/`, and the iPhone launcher prints its own. Each address you use needs its own entry.
  3. Tick *Web API*, accept the terms and click *Save*.
  4. Copy the app's *Client ID* (32 letters and numbers, not the Client secret) into Pulsewave and press Connect.

  The app's owner can always sign in. Up to five other Spotify accounts can use it once their emails are added under *User Management* on the app's page. If something goes wrong, the Spotify window in Pulsewave says what and how to fix it, for example a Redirect URI that doesn't match, an account that isn't on the user list, or a sign-in that expired.

  Sign-in uses Spotify's PKCE flow straight from the page. There's no server, and the token stays in your browser. Spotify gives Pulsewave track information but no audio, so keep capturing the sound with **Capture tab / system audio** or the mic.
- **The song card** (top right) expands smoothly when you hover it: the cover grows and the controls slide in. Previous / play / next, volume, a thick progress bar you can **drag or click** (with the time played and the time left), **Match cover colours** (the visual takes its colours from this cover), and, for Spotify songs, a **heart** that adds the song to your Liked Songs. **Text only** turns the card into a single line ("Now playing · title · artist") that expands on hover. (The heart needs one extra Spotify permission: if you connected before, press Reconnect once.)
- **Colours** (hover the colours button): take them **from the cover** (the default: a calm palette built from the album art that fades gently to the next song's colours), **from the weather**, from one of the palettes, or **My colours**, three colour pickers for lows, mids and highs with a **Reset** button. **Change colours automatically** steps through the palettes with smooth, quick blends, and its slider sets how often (every 1 to 30 seconds). `P` and `←` `→` step through all of them.
- **Lyrics:** synced lyrics come from [LRCLIB](https://lrclib.net), a free, open lyrics database, when it has the song. Click **Lyrics** (or `Y`) to turn them on or off; hover it for everything else. If there are none, Pulsewave says "No lyrics found for this song" instead of showing nothing. Styles:
  - **Subtitles:** two lines at the bottom.
  - **Karaoke:** a column in the middle with the current line large and the lines around it smaller.
  - **Behind the visuals:** big, soft words that blend with the visual (the lines melt into them where they cross), but always stay readable.
  - **Behind, moving:** the same, but the words gently grow with the music and glow with the mids, as a whole and smoothed, so they never twitch. Its **Movement** slider sets how much.
  - **Smart blend:** the words are painted into the visual itself, behind whatever it draws, so waves and lines pass in front of them. Visuals that paint a whole scene blend the words into it.
  - **Top line:** one small line at the top.

  Drag the lyrics to move them and pull their corner to make them bigger (or use the **Size** slider). **Reset place** puts them back.
- **Connected state:** once Spotify is connected, the start screen says *Connected to Spotify as (your name)* with a **Disconnect** link.

## Weather and time of day

Click **Weather** (`W`) to turn it on; hover it to type a city or use your location. Pulsewave asks for your location **once**, remembers it, and updates the weather every 15 minutes while you use it. It uses [Open-Meteo](https://open-meteo.com), which needs no account. The town name comes from OpenStreetMap. Colours follow the sky (clear, cloudy, rain, snow, fog, storm) and the time of day (dawn, daytime, golden hour, dusk, night). It also picks a visual to match: Rain when it rains, Aurora or Fireflies on a clear night, Daydream at golden hour. With Auto on, those visuals are favoured, and rain or fog slows the motion a little. A small chip shows the temperature and the conditions.

## Study mode

Press **Study** (`U`). The visuals calm down and slow behind a study desk:

- a big **clock** (24-hour or 12-hour, with or without seconds) and the date;
- the **weather**, with an editable city or "Locate me";
- a **timer** with an editable name, presets (5, 15, 25 or 50 minutes) or any length you type, start, pause and reset, and a soft chime when it ends;
- a **stopwatch** with laps;
- a line for what you're working on.

The cards step aside after 3 seconds without movement (5 seconds in fullscreen), or straight away with **Hide cards**. Study mode stays on: the visuals stay calm, the time and your timers stay in a slim strip at the top, and you can change visuals as you like. Moving the mouse doesn't bring the cards back; pressing **Study** does. Pressing Study while the cards show (or **Close study mode**) leaves study mode.

The strip also **stays at the top after you leave study mode**, as long as a timer or stopwatch is running. Hover its **⋯** button to add or remove the **time** and the **weather**, and click the **×** next to a timer or the stopwatch to clear it. The strip is pinned by default; unpin it to let it fade with everything else. The timer chimes and shows "Time's up" when it ends, whether study mode is open or not. **Focus music** opens the recommended streams and playlists. Everything is remembered.

## Player and volume

The controls have previous, play/pause, next and a volume slider. `Space` plays or pauses, `Shift` + `→` / `←` skip to the next / previous song, `M` mutes, and `+` / `−` change the volume. They control your file playlist, the demos, Spotify, or the YouTube / SoundCloud player. The analyser listens before the volume control, so the visuals don't change when you turn it down.

## Recommended for studying

**Recommended** (in the controls, and **Focus music** in study mode) lists music to study to:

- **YouTube live streams**, always there: lofi hip hop radio, jazzy lofi, classical, synthwave, a Study With Me Pomodoro stream, dark ambient and fireplace ambience. They play in a small player in the corner, which you can shrink to sound only or close.
- **Spotify playlists**, once Spotify is connected: lofi beats, chill lofi study beats, Deep Focus, Brain Food, Music for Concentration, Peaceful Piano and Jazz in the Background. They start on your active Spotify device (Premium), or open in Spotify.
- **Your link:** paste any YouTube or **SoundCloud** link (track or playlist). SoundCloud no longer lets new apps sign in to accounts, so this is how SoundCloud links in.

Picking one switches to **Calm → Tide**, the calmest look, for focusing (with **Undo**). The page can't listen to an embedded player directly, so press **Visualise it** on the player and share this tab with its audio. On an iPhone, use the mic.

## Show and hide

- **3 seconds:** after 3 seconds without moving the mouse (or touching the screen), the controls and everything on top of the visuals fade away, unless the pointer is on the controls.
- **Click the visual** to hide everything at once and close any open menu. Move the mouse (or tap) to bring it back.
- **Hover menus:** buttons with options open a small menu when you hover them (tap them on a touch screen): **Auto**, **Weather**, **Lyrics**, **Recommended**, **Colours**, **Background** and **Show**. Clicking Auto, Weather, Lyrics or Background switches it on or off; every option is inside its menu, in one place.
- **Pin** (the small pin icon on hover) keeps an item on screen while everything else fades: the band legend, the song card, the weather chip and the study strip. The study strip is pinned by default.
- **×** hides an item for good. Bring it back from **Show**: the band legend (`L`), band labels inside visuals (`K`, off by default), the song card (`I`) and the weather chip.
- `H` hides the controls until you press it again.
- **Source:** while music is playing, the start screen opens with **← Back to the visuals**, so you don't have to set anything up again.
- **Tips:** first-time users get a few short tips, one at a time (for example "Double-click Sensitivity to put it back to 1×"). Each has **Got it** and **Turn off tips**; Tuning turns them back on.

## Auto

Press **Auto** in the controls (or `A`, or **Auto-detect** on the start screen) and Pulsewave picks for you. It **listens first, then decides once per song**:

1. **Listening (about 8–20 seconds):** it measures the tempo and waits until it holds steady, and works out the style from whether the kick lands on every beat, how punchy the drums are, how busy the snares and strums are, and how forward the vocals and guitars are. It only decides once its guess is clearly ahead and has held for a few seconds. The controls show "listening… 126 BPM".
2. **Deciding:** it picks the genre profile and a palette, then the single visual that best suits the song: its tempo range, the energy you feel (drums and a driving kick count more than loudness), a steady four-on-the-floor kick versus a melodic, vocal feel, and your favourites (starred visuals count double). It also sets the speed and smoothness. Hover the Auto label to see why, for example "126 BPM, steady kick, high energy".
3. **Holding:** the visual stays for the whole song. There's no jumping on drops, breakdowns or timers. Only the sensitivity keeps adjusting gently, so the visuals stay well scaled.
4. **Next song:** a new song starts the cycle again, and Auto picks a different look from the last one. It knows a song changed when the title changes (files, demos, Spotify), or after a silence or a lasting tempo change when there's no title.

Change any setting yourself (genre, visual, palette or a slider) and Auto hands control back to you. Press Auto again to return it.

On the built-in demos it identifies electronic, techno, hip-hop, indie and ambient correctly, and picks calm visuals for ambient. **Mix of all 5** plays them one after another so you can watch it work. The guess comes from the sound alone, so it can be wrong on real songs, especially rock and pop.

## Reset

**Reset** (in the controls, and **Reset all** in Tuning) puts sensitivity, speed, the band sliders, smoothness, the switches and the current genre's palette back to their defaults, and turns Auto off. An **Undo** button appears for a few seconds in case you didn't mean it. Your favourites, genre, visual, colours you picked and poster text stay as they are.

## Genres

Pick what you're listening to on the start screen, or in the top row of the controls (`C` cycles through them). Each category lists its own visuals and changes how they react. Switching category keeps the visual on screen; pick another from the list when you want to.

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
| **Media player** | Both the kick and the snare; the whole app turns into a classic media player | Y2K |
| **★ Favourites** | The visuals you starred | Neon |

The genre also tells the BPM estimate roughly what tempo to expect. Palette and visual are remembered separately for each genre.

**Favourites:** star the visual on screen with **☆** at the end of the visuals row (or `X`). Starred visuals show a ★ and are collected in **★ Favourites**, and Auto prefers them.

## Visuals

Every visual colours the **lows** (20–250 Hz), **mids** (250 Hz–4 kHz) and **highs** (4–16 kHz) differently. The legend in the top-left corner shows which colour is which and how loud each band is.

**Backgrounds:** one background stays behind every visual, in the current colours, so it doesn't change when you change the visual. The default is **Glow and stars** (half soft glow, half night sky). Hover **Background** for Soft glow, Night sky, Nebula, Horizon, Bokeh, Retro grid, or **your own image** (upload it there; a **Dim** slider keeps the visuals readable, and it's remembered). Click Background to turn it off and on; `O` steps through the styles. Visuals that paint a whole scene (Daydream, Rain, Vinyl, Tide…) cover it.

### Calm

Relaxing visuals that stay in the background, with no flashes or sparks: **Tide** (the sea: the far waves follow the highs and the near ones the lows; the sun shines by day, warm at dawn and golden hour, and the moon by night), **Breathe** (a soft orb of light on a slow 9-second breathing cycle), plus Silk, Contours, Aurora, Daydream, Rain, Fireflies, Murmuration, Marbling and Lava lamp.

### Media player

Choosing **Media player** turns the whole app into a classic mid-2000s desktop media player: a glossy framed window with the visual in its screen, the cover, title, artist and album in a sidebar with a list of visualizations and radio streams, and a glossy transport bar with a seek bar, the time, a big round play button and volume. **More** shows all of Pulsewave's controls; **Leave player** goes back. It's an original design in the style of that era, not a copy of any real product. The visualizations:

| Visual | What it does |
| --- | --- |
| **Plasma** | A kaleidoscopic plasma in cycling colours. The lows zoom in and the mids twist it. |
| **LED spectrum** | A classic segmented analyser in green, amber and red, with peak holds, under a glowing scope line of the waveform. |
| **Vortex** | A feedback tunnel: each frame is zoomed out of the last a few times, so everything streaks outward, washed in one colour, with the waveform scribbled through the middle. |
| **Monitor**, **Monitor · one line**, **Synth** | See below. |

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

Riso poster, Cassette and Vinyl show the **song title** by default. In Tuning you can switch that to the **lyrics** being sung or **your own text**.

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
| **Wireframe** | One jagged wireframe mountain range of the spectrum, lows on the left and highs on the right. | Electronic, Techno, Rock |
| **Analyser** | A studio-style spectrum analyser: a smooth curve with a soft fill and a slower peak line over a faint frequency grid. Loud parts round off smoothly instead of hitting a flat ceiling. (It replaces Bars.) | Electronic, Hip-hop, Rock, Pop |
| **Monitor** | A patient monitor crossed with a synth scope: a heartbeat trace that fires on every kick over the moving bass (lows), a pulse wave (mids) and the raw waveform (highs), each scaled to fill its lane, with BPM and levels in big digits. | Electronic, Techno, Media player |
| **Monitor · one line** | One trace that combines lows, mids and highs, coloured by whichever leads at that moment, over faint copies of the three single traces. | Electronic, Techno, Media player |
| **Synth** | A sleek analog synth panel: a scope that keeps the waveform at a good size, and three knobs that turn with the lows, mids and highs. | Electronic, Techno, Media player |
| **Piano** | A sleek keyboard whose keys light softly from inside with the notes in the music (only the strongest ones, like a chord), under a slim synth panel. | Indie, Pop, Calm, Electronic |
| **Equations** | The music as maths, each plot beside its equation (with live values): a kick drum `k(t) = tanh(d·sin 2π∫f dt)` that restarts on every kick, its drive *d* following the lows; a sawtooth `s(x) = Σ sin(kx)/k` drawn by its rotating circles, one cycle per beat, with *K* sines following the highs; and four voices `m_j(n)`, each the strongest note in its register, stepping on the beat with note names. | Electronic, Techno |
| **Halo** | The song in the middle: its cover in a circle with the title and artist under it, ringed by fine silk lines. The lows swell the inner rings, the mids ripple the middle ones, the highs shimmer on the outer ones. | Electronic, Techno, Hip-hop, Pop, Calm |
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
  - the text on the poster, cassette and record label (song title, lyrics or your own text);
  - your Spotify connection;
  - switches for beat flashes, a new palette on every drop (when Auto is off), trails, particles, tips, **Auto-change visual** (moves to the next visual in the genre every ~30 s, on a beat) and **Cursor interaction**. With cursor interaction on, the waves lean towards the pointer, moving through Waves or Orbit plucks the strings, and clicks or drags send ripples and sparks in every visual. It's off by default.
- Your settings are saved in the browser.

| Key | Action |
| --- | --- |
| `Space` / `M` / `+` `−` | Play or pause / mute / volume |
| `Shift` + `→` `←` | Next / previous song |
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
