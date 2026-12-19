# Pulsewave

An interactive music visualizer that runs in the browser. Fifty visuals in categories (Electronic, Techno, Indie, Hip-hop, Rock, Ambient, Pop, Calm, Nature, Vocals, Lyrics, Media player and your Favourites) react to whatever you're playing. It shows the song with its cover and lyrics, takes its colours from the album art, can follow the weather, and has a study mode with a clock, timer and stopwatch. Lows, mids and highs each get their own colour. Each genre changes how the visuals react: Electronic locks onto the kick, Indie follows vocals, guitars and snare.

When it opens, the Pulsewave logo shows for 4 seconds: ribbons of light in magenta, violet, blue and cyan unfold from the centre and flow behind the name, tapering to a fine line at both edges; in the last two seconds they swell with one heartbeat ("t-teg"), then it fades. A click or any key skips it. The same flowing logo sits at the top of the start screen and, small, in the top-left corner while the visuals play: clear while you move the mouse, a faint mark after 7 seconds without movement. Twice a minute (and when you point at it) its ribbons swell with a heartbeat and a small ripple runs through the name, each gap opening a little more than the one before. It keeps whatever opacity it has: faded stays faded. Click it to open the setup page (sources and categories), with **← Back to the visuals**. **Show → Logo** switches between **Waves** (the default) and the classic **Bars** logo (equalizer bars next to the name).

## Open it on the web

**https://aymenbjr.github.io/pulsewave/** is the whole app, served by GitHub Pages from this repository's `main` branch. Every push to `main` updates it within a minute or two. It works on an iPhone as well, microphone included, with no computer needed. In Safari, Share → *Add to Home Screen* opens it like an app. On Android, Chrome offers **Install app** (or ⋮ → *Add to Home screen*): it opens full screen with its own icon, and also opens without a connection (it always loads the newest version when online). For Spotify, add that address as a Redirect URI in your Spotify app.

## Run it

**Easiest: `pulsewave.py`.** It's a single file with the whole page built in.

- **Windows:** double-click `pulsewave.py`. If it opens in a text editor instead, open a terminal in its folder and run `py pulsewave.py`, or `python pulsewave.py`.
- **macOS / Linux:** run `python3 pulsewave.py`.

It opens Pulsewave in your browser at **`http://127.0.0.1:8787/`**, which is also the Redirect URI to give Spotify. Leave its window open while you use Pulsewave. It only ever serves Pulsewave, never a list of files, and it won't share its port with another server. If 8787 is busy, for example because another Pulsewave window is open, it uses 8788 and tells you.

You can also open `index.html` directly. Audio files and the demos work that way, but the browser blocks the microphone, tab capture and Spotify on pages opened as a file. To serve it yourself instead, run `python3 -m http.server 8787 --bind 127.0.0.1` in the folder that contains `index.html`. If you see a list of files, that folder has no file named exactly `index.html`.

After changing `index.html`, first run `python3 tools/csp.py` (see **Security** below: without it, browsers refuse to run the changed page). Then rebuild the launchers with `python3 tools/make_launcher.py` (it writes `pulsewave.py` and `pulsewave-iphone.py`) and the claude.ai copy with `python3 tools/make_claude_page.py` (it writes `build/pulsewave-claude.html`).

## Audio sources

| Source | Use it for |
| --- | --- |
| **Share my screen's sound** | One click for everything your computer plays (the Spotify app, YouTube, games): it opens Chrome/Edge's share dialog on *Entire screen* with system audio on, so you only confirm. With Spotify connected (Tuning → Spotify), the song card, cover and lyrics follow what Spotify plays. Best on Windows; on a Mac, system audio needs a recent macOS and Chrome. |
| **Capture a tab** | Spotify Web, YouTube, SoundCloud and other sites in one Chrome/Edge tab. Keep "Share tab audio" on. |
| **Microphone / line-in** | Speakers in the room, or a loopback device (BlackHole on macOS, VB-Cable on Windows) to capture desktop apps. |
| **Audio file** | Click to open a file, or drag one onto the page. |
| **Just the visuals** | No music at all: a calm wallpaper. A quiet, slowly drifting chord that you don't hear keeps the visual gently moving; it opens on a Calm visual (Northern lights the first time) and turns Auto off. Close the start screen with **×** to get the same. |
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

## Android and the Play Store

The website is an installable app (a PWA): `manifest.webmanifest` gives it its name, icons and full-screen mode, and `sw.js` (a service worker) lets it open offline. The service worker always asks the network first, so updates show straight away, and an open page checks every few minutes: when a new version is out, a small bar says **A new version of Pulsewave is ready** with **Refresh** and **Later**, it only keeps the app's own files, and never a page address carrying a Spotify sign-in code. Icons are in `icons/` (drawn by `NODE_PATH=$(npm root -g) node tools/make_icons.js`), including `icons/play-store-512.png` for the store listing.

### The Android app (`android/`)

**Download:** [`android/dist/pulsewave-1.0.0.apk`](android/dist/pulsewave-1.0.0.apk). On the phone, open the file and allow installing from your browser or Files app when Android asks (Settings → Apps → Special access → Install unknown apps). It needs Android 8 or newer.

It runs Pulsewave full screen (no browser bar, the screen stays awake) and always loads the newest version of the website, so every push here updates it too. With no connection it opens the copy built into the app. What it adds over the website:

- **This phone's sound:** the first button on the start screen. The visuals follow whatever the phone is playing (the Spotify app, YouTube, any app) with nothing to set up, even with headphones or Bluetooth speakers. It uses Android's audio visualizer on the phone's output, which Android files under the **microphone** permission, so it asks for that once. The sound is only measured on the phone, never recorded or sent. A few phones (some Samsung and Xiaomi models, or with "Dolby Atmos" style effects on) give apps silence here; the microphone still works there.
- **Microphone, files, weather:** the usual Android permission prompts; audio files open from the phone's Files app.
- **Spotify:** the sign-in happens inside the app and comes back to it, so the song card, cover and lyrics work as on the website (the Redirect URI stays `https://aymenbjr.github.io/pulsewave/`).
- **Links** to other sites open in your browser. Only Pulsewave's own pages can talk to the app's sound reader.

**Building it:** `python3 tools/make_android.py` (add `--bundle` for the `.aab` the Play Store wants). It copies `index.html` into the app, draws the launcher icons from `icons/`, and builds a signed release into `android/dist/`. It needs Java 17+, the Android SDK (`ANDROID_HOME`, platform 35, build-tools 35) and your signing key in `~/.gradle/gradle.properties`, never in this repository:

```
PULSEWAVE_KEYSTORE=/path/to/pulsewave-upload.jks
PULSEWAVE_KEYSTORE_PASSWORD=…
PULSEWAVE_KEY_ALIAS=upload
PULSEWAVE_KEY_PASSWORD=…
```

Make the key once with `keytool -genkeypair -v -keystore pulsewave-upload.jks -alias upload -keyalg RSA -keysize 4096 -validity 10000` and keep it (and its password) safe: every update must be signed with the same key. The APK in `android/dist/` was signed with a temporary key; when you switch to your own key, uninstall that one first.

**Play Store:**

1. A Google Play developer account (a one-time fee).
2. Build with your own key: `python3 tools/make_android.py --bundle`, then upload `android/dist/pulsewave-1.0.0.aab`. Play App Signing keeps the final key; yours becomes the upload key.
3. The store listing: the app name, `icons/play-store-512.png`, screenshots, and the privacy policy at **https://aymenbjr.github.io/pulsewave/privacy.html**.
4. In *App content*, declare the **microphone** permission: it's used to react to the phone's sound and the room's sound, only on the device, never recorded or sent. Location (coarse) is only for the weather, when you turn it on.
5. For each update, raise `versionCode` (and `versionName`) in `android/app/build.gradle`.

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
- **The song card** (top right) unfolds smoothly when you hover it and stays open 3 seconds after you leave, so it never snaps shut. It only opens on hover: switching between the full card and **Text only** folds it back. **Drag it** anywhere (double-click its ⠿ grip to put it back in the corner), or press **–** to shrink it to a small round cover; click the cover to bring the card back. When open, the cover grows and the controls slide in: previous / play / next, volume, a thick progress bar you can **drag or click** (with the time played and the time left), **Match cover colours** (the visual takes its colours from this cover), and, for Spotify songs, a **heart** that adds the song to your Liked Songs. **Text only** turns the card into a single line ("Now playing", the title, then the artist, shortened with … if it's long) that expands on hover. (The heart needs one extra Spotify permission: if you connected before, press Reconnect once.)
- **Colours** (hover the colours button): take them **from the cover** (the default: a calm palette built from the album art that fades gently to the next song's colours), **from the weather**, from one of the palettes, or **My colours**, three colour pickers for lows, mids and highs with a **Reset** button. **Change colours automatically** drifts through the palettes in one slow, continuous gradient, so you never see a jump, and its slider sets the pace. `P` and `←` `→` step through all of them.
  **↺ Best colours for this visual** (in the colours menu) forgets every colour choice for the visual on screen and goes back to the colours it was designed with, or the cover's when it shows the song.
  Some visuals bring their own colours: **Tide** and **Daydream** follow their sky (Ember by day, Sunset at sunset, Cobalt by night), **Rain** is Dusk, **Piano lights** Ice and **Northern lights** Aurora. **Halo**, **Pulse**, **Orbit** and **Vinyl**, which show the song's cover, always take the cover's colours. Pick colours while one of them is on and your choice sticks for that visual; **Reset** forgets it.
- **Lyrics:** synced lyrics come from [LRCLIB](https://lrclib.net), a free, open lyrics database, when it has the song. That includes songs played from **YouTube** and **SoundCloud** links: Pulsewave asks YouTube for the video's title (and reads "Artist - Song (Official Video)" style titles), and the players report the position (live streams have no lyrics).
- **Music in another tab** (say YouTube, captured with *Capture tab*): browsers don't let one page see what another tab is playing, so a small **What's playing?** box appears by the song card. Paste the YouTube link or type "Artist - Song" and the song card shows it, with the cover for YouTube links. Lyrics need the song's position, so for those, play the link from **Recommended → Your link** instead. Click **Lyrics** (or `Y`) to turn them on or off; hover it for everything else. If there are none, Pulsewave says "No lyrics found for this song" instead of showing nothing. Styles:
  - **Subtitles:** two lines at the bottom.
  - **Karaoke:** a column in the middle with the current line large and the lines around it smaller.
  - **Behind the visuals:** big, soft words that blend with the visual (the lines melt into them where they cross), but always stay readable.
  - **Behind, moving:** the same, but the words gently grow with the music and glow with the mids, as a whole and smoothed, so they never twitch. Its **Movement** slider sets how much.
  - **Smart blend:** the words are painted into the visual itself, behind whatever it draws, so waves and lines pass in front of them. Visuals that paint a whole scene blend the words into it.
  - **Top line:** one small line at the top.

  Drag the lyrics to move them. If you leave them low on the screen, they rise above the controls whenever the controls show, so you can always grab them again. The **⤢** icon at their top-right corner resizes them: drag it, or click it for the next size. The **Size** slider in the Lyrics menu works for every style, and **Reset place** puts them back.
  The **Lyrics** category picks visuals that leave room for the words, and choosing it turns lyrics on in **Smart blend**. **Lyric print** shows the line being sung as a big risograph print, or the song's title with "No lyrics available".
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

**The strip works like the Dynamic Island** on an iPhone or Mac: a compact black pill with just the numbers. With the pointer on it (a tap on a phone), it grows smoothly, with a little spring, to show its buttons, and settles back a moment after you leave. Inside: an **×** on the time, the weather, the timer and the stopwatch, a **⤢** to show the time, the timer or the stopwatch big, and the ⠿ grip to drag the strip anywhere (double-click the strip to put it back at the top). The **⋯** button appears only once you've closed the time or the weather, to bring them back.

**Big time, timer and stopwatch.** **Starting a timer** shows it big, soft and out of the way (Pulsewave remembers if you'd rather keep it small). The **⤢** next to the time shows a **big clock**, iPad style: the date small above, the time large and thin; the stopwatch has one too. Anything shown big leaves the strip, so it's never there twice. Several at once stack: the first one big, the others smaller under it. **Hover a big one** for a **⤡** button that sends it back to the strip; **drag it** to put it anywhere, and double-click it to put it back. Their ink follows the scene pixel by pixel: white over the dark parts, dark over the light parts (bright skies, the Engraving's paper, Breathe's orb), so every digit reads. (**Big clock** in Show turns the clock on without study mode too.) Where they go depends on the visual: in the free space above an object in the middle (Sphere, Halo, Pulse, Orbit, Vinyl, Bloom, Vortex…), never on the cover; in dark digits on Breathe's glowing orb; sitting on the horizon in Ridges, its foot just behind the far ridges; up in the sky above scenes (Tide, Daydream, Fireflies, Campfire, Northern lights, the Nature scenes); above the line of Synth, Scope, Waves, Silk and Monitor · one line, and above the Wireframe range; in dark ink on the Engraving; or behind the lines of Equations and Monitor. They always start below the strip. The strip is pinned by default; unpin it to let it fade with everything else.

**Timer font** (Show → Timer font): Thin (the default), Light, Bold, Rounded, Serif, Mono, **Digital** (seven-segment, like an alarm clock) or Classic. It applies to the big time, timer and stopwatch.

When the timer ends it chimes and says "Time's up", with **Start again** (also in the strip as **↻** and on the timer card). **Leaving study mode** (Study again while the cards show, or **Close study mode**) also stops the timer and the stopwatch. Hiding the cards keeps them running. **Focus music** opens the recommended streams and playlists. Everything is remembered.

## Player and volume

The controls have previous, play/pause, next and a volume slider. `Space` plays or pauses, `Shift` + `→` / `←` skip to the next / previous song, `M` mutes, and `+` / `−` change the volume. They control your file playlist, the demos, Spotify, or the YouTube / SoundCloud player. The analyser listens before the volume control, so the visuals don't change when you turn it down.

## Recommended for studying

**Recommended** (in the controls, and **Focus music** in study mode) lists music to study to:

- **YouTube live streams**, always there: lofi hip hop radio, jazzy lofi, classical, synthwave, a Study With Me Pomodoro stream, dark ambient and fireplace ambience. They play in a small player in the corner. It starts small (just the title and buttons, the sound plays) and sits above the controls; **▢** shows the video, **▁** hides it again, **×** closes it.
- **Avicii mixes** (YouTube), mixes only, no filmed live shows: an Avicii Forever tribute mix and an hour of The Nights as a lo-fi remix. Most Avicii uploads (including the official channel's) are blocked from playing inside other sites, so only mixes that YouTube lets Pulsewave play are listed. If any video can't play here, Pulsewave says so and offers **Open on YouTube**. They keep your current visual (no switch to Tide), and the logo turns into the Avicii mark with the tribute line while one plays.
- **Spotify playlists**, once Spotify is connected: lofi beats, chill lofi study beats, Deep Focus, Brain Food, Music for Concentration, Peaceful Piano and Jazz in the Background. They start on your active Spotify device (Premium), or open in Spotify.
- **Your link:** paste any YouTube or **SoundCloud** link (track or playlist). SoundCloud no longer lets new apps sign in to accounts, so this is how SoundCloud links in.

Picking one switches to **Calm → Tide**, the calmest look, for focusing (with **Undo**). The page can't listen to an embedded player directly, so press **Visualise it** on the player and share this tab with its audio. On an iPhone, use the mic.

## Show and hide

- **5 seconds:** after 5 seconds without moving the mouse (or touching the screen), the controls and everything on top of the visuals fade away, unless the pointer is on the controls.
- **Click the visual** to hide everything at once and close any open menu; move the mouse to bring it back. **Double-click it** to go full screen with everything hidden (double-click again to come back). With **Cursor interaction** on, a click belongs to the visual (spinning the Sphere, a droplet on Contours…), so it doesn't hide anything; double-click still goes full screen. On a phone, a tap hides or shows the controls.
- **Hover menus:** buttons with options open a small menu when you hover them (tap them on a touch screen): **Auto**, **Weather**, **Lyrics**, **Recommended**, **Colours**, **Background** and **Show**. Clicking Auto, Weather, Lyrics or Background switches it on or off; every option is inside its menu, in one place.
- **Pin** keeps an item on screen while everything else fades: the band legend, the song card, the weather chip and the study strip. The pin icon only shows when you hover the item, pinned or not. The study strip is pinned by default.
- **Dragging things** (the big time, timer or stopwatch, the strip, the song card, the lyrics): dashed lines show the middle of the screen and a ring marks where the item started; it snaps to them, and letting go on the ring puts it back.
- **Tuck the controls away:** the light round **⇥** button at the top right of the upper bar folds all the controls into a small pill at the bottom right with only the current category and visual (‹ › still change the visual); click it to bring everything back.
- **Arrows** at the left and right edges switch to the previous and next visual (or `←` `→`). They show with the controls, but using them never brings the controls up: a click on an arrow hides the controls and leaves only the arrows for a few seconds, so you can keep clicking through the visuals. The `←` `→` `↑` `↓` keys also change the visual or colours without showing anything. The rows of visuals and categories also get small **‹ ›** arrows, and fade at the edge, when more is hidden to the side.
- **×** hides an item for good. Bring it back from **Show**: the band legend (`L`), band labels inside visuals (`K`, off by default), the song card (`I`) and the weather chip. **Song in the visual** in the same menu removes the cover and title from the middle of Halo, Pulse, Orbit and the Vinyl label (Halo then shows a soft core of light). **Spin the cover** turns it slowly like a record, with grooves and a hole in the middle; you can also just hover the cover in the middle of Orbit, Pulse or Halo and click it (or tap it), and a small **Spin the cover / Stop spinning** button shows while you hover. The song title under it stays still, and the rings pass in front of it. **Text in visuals** (`J`) hides the equations and readouts in Equations and Monitor, so the plots take the whole width.
- **The logo on light scenes** turns dark by itself (on the posters, the Engraving paper…), so it always stays readable.
- **Avicii tribute:** when an Avicii song plays, the Λ and V in the PULSEWAVE logo turn into the two-triangle Avicii mark in its rainbow colours (blue, cyan and pink on the left, pink, orange and yellow on the right), and *"Live a life you will remember"* (Avicii, The Nights) shows under the logo, with "The Nights · Avicii" and "In memory of Tim" beneath it. Hover it for **×** to hide it for that song; it also goes away by itself when the song ends or changes, and the logo goes back to normal.
- **Lyrics blended behind Ridges and Flyover** sit up in the sky, above the landscape, unless you've moved them.
- **Song in the middle of Breathe:** the cover sits in the orb, too. Hover any cover in the middle (Breathe, Halo, Pulse, Orbit, Vinyl) and a small **×** shows at its top right: it takes the song off that one visual (with Undo); **Cover in the middle** on the song card puts it back on the visual on screen, and **Show → Song in the visual** brings it back everywhere.
- **Night mode for bright visuals** (Show → Night mode): Engraving, Riso poster and Lyric print are light paper scenes. The quickest switch is the **☾** button next to the ☆ (it shows on those visuals; **☀** turns it back). **Auto** turns them dark at night (by your weather location's sunset and sunrise, or roughly 19:20 to 5:50 without weather), **On** always, **Off** never.
- `H` hides the controls until you press it again.
- **Source:** while music is playing, the start screen opens with **← Back to the visuals**, so you don't have to set anything up again.
- **A click that hides everything** also clears any message on screen, and the logo stays 4 seconds before it fades to its faint mark.
- **Double-click to put things back:** anything you've moved goes back to its place with a double-click on it: the song card, the study strip and the lyrics (their size too).
- **Tips:** first-time users get a few short tips, one at a time (for example "Double-click Sensitivity to put it back to 1×"). Each has **Got it** and **Turn off tips**; Tuning turns them back on.

## Auto

Press **Auto** in the controls (or `A`, or **Auto-detect** on the start screen) and Pulsewave picks for you. It **listens first, then decides once per song**:

1. **Listening (about 8–20 seconds):** it measures the tempo and waits until it holds steady, and works out the style from whether the kick lands on every beat, how punchy the drums are, how busy the snares and strums are, and how forward the vocals and guitars are. It only decides once its guess is clearly ahead and has held for a few seconds. The controls show "listening… 126 BPM".
2. **Deciding:** it picks the genre profile and a palette, then the single visual that best suits the song, always from one set of visuals that read well with any music (Waves, Silk, Pulse, Synth, Orbit, Sphere, Ridges, Flyover, Contours, Daydream, Rain, Bloom, Lava lamp, Tide, Scope and Terrain). It weighs its tempo range, the energy you feel (drums and a driving kick count more than loudness), a steady four-on-the-floor kick versus a melodic, vocal feel, and your favourites (starred visuals count double). It also sets the speed and smoothness. Hover the Auto label to see why, for example "126 BPM, steady kick, high energy".
3. **Holding:** the visual stays for the whole song. There's no jumping on drops, breakdowns or timers. Only the sensitivity keeps adjusting gently, so the visuals stay well scaled.
4. **Next song:** a new song starts the cycle again, and Auto picks a different look from the last one. It knows a song changed when the title changes (files, demos, Spotify). With no title (a captured tab, the microphone, a long mix), it makes a fresh choice every 3 minutes, never on a quiet gap or a tempo change.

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
| **Nature** | Slowly and smoothly; each scene keeps its own colours | Each scene's own |
| **Vocals** | Follows the voice (the vocal range, not the kick): the note being sung, the melody, the tone | Dusk |
| **Lyrics** | Softly; visuals that leave room for the words, and lyrics switch on, blended behind | Dusk |
| **Media player** | Both the kick and the snare; the whole app turns into a classic media player | Y2K |
| **★ Favourites** | The visuals you starred | Neon |

The genre also tells the BPM estimate roughly what tempo to expect. Palette and visual are remembered separately for each genre.

**Favourites:** hover any visual's name and a **☆** appears at its edge (the row never moves, so every visual stays easy to click): click it to add that visual (click the ★ again to remove it). The **☆** at the end of the visuals row (or `X`) stars the visual on screen. Starred visuals show a ★ and are collected in **★ Favourites**, and Auto prefers them.

## Visuals

Every visual colours the **lows** (20–250 Hz), **mids** (250 Hz–4 kHz) and **highs** (4–16 kHz) differently. The band legend (off by default, `L` or **Show**) shows which colour is which and how loud each band is.

**Backgrounds:** one background stays behind every visual, in the current colours, so it doesn't change when you change the visual. The default is **Night sky**: a deep sky with a barely visible Milky Way, a thousand still stars, a few hundred that twinkle gently, a handful of bright ones with a soft glow, and a shooting star about once a minute, kept dim so the visuals stay in front. Hover **Background** for Glow and stars, Soft glow, Nebula, Horizon, Bokeh, Retro grid, or **your own image** (upload it there; a **Dim** slider keeps the visuals readable, and it's remembered). Click Background to turn it off and on; `O` steps through the styles. Visuals that paint a whole scene (Daydream, Rain, Vinyl, Tide…) cover it.

### Calm

Relaxing visuals that stay in the background, with no flashes or sparks: **Tide** (the sea: the far waves follow the highs and the near ones the lows), **Northern lights** (sharp, faceted mountains in a flat poster style: dark teal faces, planes catching the aurora's light, a glowing rim along the ridges and a dusting of snow; a tall peak in the middle with its shoulder, peaks either side and pale ranges far behind, pine-covered hills in front, all mirrored in a lake, under a realistic aurora: curtains with a bright green lower edge and fine rays fading up through teal into violet, a thin pink fringe, folding slowly, mirrored in a lake), **Breathe** (a soft orb of light on a slow 9-second breathing cycle), plus Silk, Contours, Aurora, Daydream, Rain, Fireflies, Piano lights, Murmuration, Marbling and Lava lamp.

Leaving Tide puts Sensitivity back to 1×. **The sky** in every scene with a sun or a moon (Tide, Daydream, Golden hour, Dusk, Line art, Fireflies): pick **Sun**, **Sunset**, **Full moon**, **Crescent** or **Cycle all** (one continuous time-lapse round all four, never pausing; **Cycle speed** in the same menu sets 5 to 120 seconds per stage, 30 by default, and a double-click puts it back). Your choice is remembered and applies to all these scenes with the button next to the ☆, or by hovering the chip of the visual on screen. **Auto** follows the time of day in Tide and Daydream and keeps each other scene's own look. A change never jumps: the sky runs like a time-lapse. The sun sinks and reddens, the sky darkens and the moon rises, and full and crescent morph into each other; the crescent drifts a little to the right as it wanes. The colours follow: Ember by day, Sunset at sunset, Cobalt by night. Night skies have stars and the odd shooting star, every 6 to 20 seconds or so; so do Fireflies, Campfire, Piano lights and Northern lights.

### Vocals

Visuals that follow the singer rather than the beat. A fine note analyser finds the strongest note in the singing range (A2 to C6) every frame, so they show what the voice is doing:

| Visual | What it shows |
| --- | --- |
| **Melody** | The voice as a line of light scrolling right to left over nine seconds: its height is the note being sung (with faint lines and labels at C3, C4, C5), its thickness how loud. Between sung lines it stays, faint. The note being sung shows next to the bright end. |
| **Choir** | Twelve threads of light, one per note name (C to B). A thread hums, glows and swings when its note is sung in any octave, so a melody plays across them like a harp. |
| **Aura** | The tone of the voice as soft veils of light around the centre: the warm body of the voice (300–800 Hz), its clarity (800 Hz–2 kHz) and its breath and air (2–4 kHz), each shaped around the circle by the vocal sound. A sung note breathes a slow ring outward. |

Silk, Halo, Aurora, Daydream, Breathe, Piano lights and Lyric print are in Vocals too. In the Vocals category every visual listens to the vocal range more and the kick less. Tested with a generated sung melody (A3, C4, E4, G4): Melody and Choir followed every note.

### Nature

Mountains and wild places, each drawn in the style of a reference picture and starting in its colours (the palettes are in the Colours menu too, and automatic colour changes leave them alone):

| Visual | What it is |
|---|---|
| **Blue hour** | Range after range of hazy blue mountains under a sky going from blue to peach, a snowy volcano and jagged peaks on the far skyline, mist in every valley, wooded ridges in front. Each range breathes gently with one band; the glow on the horizon with the lows. |
| **Golden hour** | A painted sunset: brushy streaks of cloud drifting, a glowing sun that swells with the lows, layered mountains from a sunlit peak to black hills, a tall pine lit on the sun's side that sways with the mids, and now and then a few birds crossing, flapping faster with the mids. |
| **Dusk** | A flat, quiet scene: a pale sun over soft layered hills in sage, cream, peach and slate, rising and falling a little with the music. |
| **Engraving** | A gold woodcut in a circle on cream paper: sun and crescent moon, rays of sky, hatched mountains, pines, a tent whose fire dances with the music, a river flowing past; the sky's rays ripple with the music, the inner ones with the lows and the outer ones with the highs. |
| **Line art** | Mountains drawn with flowing gold lines that gather at the summits, under a gold moon. Try the **Slate line** and **Blue line** colours for the other two looks. |
| **Terrain** | Line-drawn mountains in perspective behind a plain, gold on charcoal; every kick sends a wave rolling through the rows, and the mountains rise with the lows. |

Northern lights, Tide, Daydream, Fireflies, Campfire and Murmuration are in Nature too.

### Media player

Choosing **Media player** turns the whole app into a classic mid-2000s desktop media player: a glossy framed window with the visual in its screen, the cover, title, artist and album in a sidebar with a list of visualizations and radio streams, and a glossy transport bar with a seek bar, the time, a big round play button and volume. Opening it switches to one of its own visualizations (Vortex the first time). The study strip moves into the player's top bar, and a big time, timer or stopwatch becomes a glassy readout in an old Windows face at the top of the screen. **More** shows all of Pulsewave's controls; a click on the screen puts them away again until you press More. **Leave player** goes back. It's an original design in the style of that era, not a copy of any real product. The visualizations:

| Visual | What it does |
| --- | --- |
| **Plasma** | A kaleidoscopic plasma in cycling colours. The lows zoom in and the mids twist it. |
| **LED spectrum** | A classic segmented analyser in green, amber and red, with peak holds, under a glowing scope line of the waveform. |
| **Vortex** | A feedback tunnel: each frame is zoomed out of the last a few times, so everything streaks outward, washed in one colour, with the waveform scribbled through the middle. |
| **Scope** | A classic oscilloscope: the waveform as a bright phosphor line with a short afterglow. |
| **Flames** | The spectrum as a wall of flames: lows in the middle, highs at the sides, each feeding a flame that rises, flickers and fades. |
| **Swirl** | Soft coloured smoke turning round the middle: six lights orbit and leave trails; the lows push it out and the mids turn it. |
| **Kaleido** | A twelve-fold kaleidoscope of petals and bent spokes drawn from the waveform and the spectrum. |
| **Starburst** | Spikes bursting all round the middle, one per frequency, turning slowly; kicks send rings out. |

### Indie

| Visual | What it does |
| --- | --- |
| **Daydream** | Paper hills under a warm sun, a low sunset sun, or the moon on a starry night (see The sky above). The sun breathes with the mids, snares and strums flash a light leak, and the hills trace lows, mids and highs. |
| **Piano lights** | A full keyboard along the bottom, reading notes from the fine note analysis. Every note you hear lights its key and sends a column of light up into an aurora sky, with the note's name riding on top. At most six notes at once, so it reads like playing. |
| **Lyric print** | The line being sung, set big as a two-colour risograph print, each word stretching with its slice of the music, with the next line underneath. Without lyrics it prints the song's title and "No lyrics available". |
| **Vinyl** | A record spinning at 33⅓. The outer grooves glow with the lows and the inner grooves with the highs. Hits send ripples across the record, the strobe dots light up with the highs, and the label is the song's cover (or your text), turning with the record. |
| **Cassette** | A real-looking tape: a smoked shell, a paper label with the title written on it in pen, and the artist written by hand in white marker on the lower edge. The tape packs follow how far into the song you are (files, Spotify and links with a known length). Three backlit VU meters move with the lows, mids and highs, and the REC light blinks on hits. |
| **Rain** | A quiet city through a rainy window, each light coloured by band, a light rain falling outside and new drops landing on the glass. A few slow cars pass, the highs bring the odd running drop, and a drop brings lightning. |
| **Fireflies** | A meadow at night. Fireflies drift lazily and glow with their band (low, middle and high fliers), flash together on hits, and the grass sways with the mids. The moon wanes to a crescent and back over about four minutes. |
| **Murmuration** | A flock of starlings at dusk. The mids pull the flock together, hits send a shock wave through it, and the lows make the telephone wires hum. |
| **Marbling** | Japanese suminagashi. Every hit drops ink into water, pushing the older rings outward, and the mids stir the water. |
| **Bloom** | Sunflowers. The petals stretch with the mids, and the golden-angle seed head runs from lows at the centre to highs at the rim. Petals fall on hits. |
| **Lava lamp** | Warm wax blobs that rise and merge. Big blobs follow the lows, medium ones the mids and small ones the highs. |
| **Campfire** | A steady fire under the stars: the flames grow with the lows and lick gently with the mids, and the highs and every hit throw sparks. |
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
| **Pulse** | A heart of light around the song's cover (title and artist below): the glow swells with the lows, every kick sends out a shockwave, a ring of mids lives around it and the highs shoot fine filaments outward. | Electronic, Techno, Hip-hop, Rock, Pop |
| **Wireframe** | One jagged wireframe mountain range of the spectrum, lows on the left and highs on the right, low on the screen above a light horizon line that ripples very slightly with the music. | Electronic, Techno, Rock |
| **Analyser** | A studio-style spectrum analyser: a smooth curve with a soft fill and a slower peak line over a faint frequency grid. Loud parts round off smoothly instead of hitting a flat ceiling. (It replaces Bars.) | Electronic, Hip-hop, Rock, Pop |
| **Monitor** | A patient monitor crossed with a synth scope: a heartbeat trace that fires on every kick over the moving bass (lows), a pulse wave (mids) and the raw waveform (highs), each scaled to fill its lane, with BPM and levels in big digits (hide them with **Text in visuals**). | Electronic, Techno |
| **Monitor · one line** | One trace that combines lows, mids and highs, coloured by whichever leads at that moment, over faint copies of the three single traces. | Electronic, Techno |
| **Synth** | Just the waveform: a glowing trace, smoothed so it flows without jitter, with faint echoes; lows colour the left and highs the right. The **Sensitivity** slider sets its size. | Electronic, Techno |
| **Piano** | A sleek keyboard whose keys light softly from inside with the notes in the music (only the strongest ones, like a chord), under a slim synth panel. | Indie, Pop, Calm, Electronic |
| **Equations** | The music as maths, each plot with its equation small on the side (hide the equations with **Text in visuals** and the plots take the whole width): the music's own waveform through `y(t) = tanh(d·x(t))`, smoothed so it's calm, its drive *d* following the lows; a sawtooth `s(x) = Σ sin(kx)/k` drawn by its rotating circles, which swell and speed up with the bass; and the **melody of four voices** (bass, low, middle, high), each the strongest note in its range from a fine note analysis, drawn as a line in time with note names, so you can follow leads and basslines. **Scroll** over the notes to look back up to 2½ minutes; it drifts back to now after a few seconds. | Electronic, Techno |
| **Halo** | The song in the middle: its cover in a circle (YouTube's black bars cropped away) with the title and artist under it, ringed by fine silk lines. The lows swell the inner rings, the mids ripple the middle ones, the highs shimmer on the outer ones. | Electronic, Techno, Hip-hop, Pop, Calm |
| **Orbit** | Circular strings that pulse on the kick, around the song's cover. | Electronic, Ambient |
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
  - (double-click, or double-tap, any slider here to put it back to its default, like in Adobe apps);
  - **smoothness**, which sets how quickly the visuals fall back after a hit;
  - the text on the poster, cassette and record label (song title, lyrics or your own text);
  - your Spotify connection;
  - switches for beat flashes, a new palette on every drop (when Auto is off), trails, particles (the little sparks thrown off on beats; off by default), tips, **Auto-change visual** (moves to the next visual in the genre every ~30 s, on a beat) and **Cursor interaction**. With cursor interaction on, the pointer moves the 3D visuals: drag the **Sphere** to spin it, and it follows your hand (it keeps turning a little after you let go). **Ridges** and **Wireframe** lean towards the pointer, **Flyover** steers with it and the **Contours** hill follows it. On flat visuals the pointer leaves a **trail**: pick **Stardust**, **Light painting**, **Ripples**, **Embers** or **Smoke** under *Pointer trail* (or Off). A **click** does something that suits the visual: a small water droplet whose fine rings spread and fade on **Contours**, ink on **Marbling**, a drop on the **Rain** window, small rings that wobble with the swell on the **Tide** sea, fireflies lighting up where you click; elsewhere nothing. Turning it off brings every visual back to its centred default. It's off by default.
- **WASD** turn the 3D visual on screen (Sphere, Ridges, Flyover, Wireframe, Contours), with or without cursor interaction; it stays where you leave it until you switch visual. On other visuals W, A and S keep their usual jobs.
- Your settings are saved in the browser.

| Key | Action |
| --- | --- |
| `Space` / `M` / `+` `−` | Play or pause / mute / volume |
| `Shift` + `→` `←` | Next / previous song |
| `←` `→` | Previous / next visual |
| `↑` `↓` / `P` | Colours: cover, weather, or a palette |
| `W` `A` `S` `D` | Turn the 3D visual on screen (on other visuals: W weather, A Auto, S source) |
| `J` | Text in visuals (equations, readouts) |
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

BPM is estimated by autocorrelating onsets over the last ~12 seconds, checking that the beat also repeats two and three beats later (which settles half and double tempo). The first value comes after about 8 seconds, and a new value has to hold for a few seconds before the number changes, so it doesn't jump around. The built-in demos read 126, 132, 96 and 90 BPM and then don't change.

## Security

Pulsewave is one static page with no server and no accounts of its own. To keep it safe to put online:

- **Content Security Policy** (a `<meta>` tag at the top of `index.html`): the browser runs only the page's own script, recognised by its SHA-256 hash, and lets the page talk only to the services it uses (Spotify, LRCLIB, Open-Meteo, OpenStreetMap, SoundCloud, and YouTube for video titles) and embed only YouTube and SoundCloud players. Nothing that arrives from outside, such as song titles, file tags, lyrics or city names, can run as code; it's only ever shown as text. **After any change to `index.html`, run `python3 tools/csp.py`**, which updates the hash (`--check` only checks). Otherwise browsers refuse to run the page.
- **No framing:** inside another site's frame, the page shows only an "Open Pulsewave" link, so nobody can lay it under their own page to trick clicks.
- **Outside text is capped:** titles, artists and lyrics are trimmed to a sane length with control characters removed. Covers are only accepted from https, your own files or images. Messages from the YouTube and SoundCloud players are accepted only from the player Pulsewave embedded.
- **Spotify sign-in** uses PKCE with a random secret per sign-in and checks the `state` value, so a forged sign-in link can't connect someone else's account. The token stays in your browser's storage, and Disconnect removes it. There's no client secret anywhere.
- **Privacy:** audio is analysed in your browser and never uploaded. There are no cookies, analytics or tracking. Links to other sites don't pass on the page address (`noreferrer`), and other requests send only the site's origin.
- **Installable app:** the service worker only handles the app's own files, always prefers the network, and never stores a page address with a query (that's where a Spotify sign-in code arrives). The policy allows it as `worker-src 'self'`.
- **The launchers:** `pulsewave.py` answers only at `127.0.0.1` / `localhost` on its port and refuses any other Host name, which stops other websites reaching it through DNS tricks. `pulsewave-iphone.py` answers only devices on your home network, only at the addresses it printed, and its http→https redirect never points anywhere else. Both send `nosniff`, no-framing, no-referrer and a Permissions-Policy, and don't reveal their Python version.
- **The TV's PC link** (`tv/pulsewave-link.py`): a TV must give a 4-digit pairing code (kept in `~/.pulsewave-link-code`, so the TV only types it once); after 5 wrong codes in a minute that device has to wait. Only devices on the home network can connect, at most 4 TVs, and only the link's own page on the PC can send sound levels (other websites are refused by their origin). It only ever carries sound levels, never audio. Its page has its own Content Security Policy.
- **The TV app** has its own Content Security Policy, computed for its compiled script: it can only reach SomaFM, LRCLIB, the weather services and your PC's link.
- **Headers:** GitHub Pages can't set security headers. If you move to Netlify or Cloudflare Pages, the `_headers` file adds them: `frame-ancestors 'none'`, HSTS, `nosniff` and a Permissions-Policy that allows only the microphone, screen capture, location and wake lock this app uses.

Before a public launch, a few things are outside the code:

- **Spotify:** in Spotify's development mode, only you and up to five people you add can connect. For everyone else, apply for extended access in the Spotify developer dashboard, which asks for a privacy policy.
- **Privacy policy:** `privacy.html` (live at https://aymenbjr.github.io/pulsewave/privacy.html) covers the microphone, Spotify, lyrics, weather, YouTube/SoundCloud and hosting. Use it for Spotify's extended access and the Play Store.
- **Attribution:** keep the weather credit (Open-Meteo, OpenStreetMap) in the Weather menu, and LRCLIB's in the README.

Audio is analysed in your browser with the Web Audio API and is never uploaded. The only network requests are the optional ones above: song names go to LRCLIB for lyrics, your location or city goes to Open-Meteo and OpenStreetMap for the weather, and Spotify gets requests only once you've connected it.
