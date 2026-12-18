# Pulsewave TV

Pulsewave as an app for LG TVs with webOS, made for the **LG C1** (webOS 6). It has the same visuals, genres, Auto, colours, backgrounds, lyrics and study mode as the web app. You drive it with the Magic Remote, and it has its own sound sources.

The web app, `pulsewave.py` and `pulsewave-iphone.py` aren't changed by any of this: the TV app is built from a copy of `index.html`.

## What it listens to

A TV app can't hear what other TV apps play (Spotify, YouTube, Netflix), and it can't use the remote's microphone. So Pulsewave TV has three sound sources of its own:

- **Radio:** 12 electronic, chill and ambient stations from [SomaFM](https://somafm.com), listener-supported radio from San Francisco. The app plays them itself, so it needs no other device. The song on air shows with the station's logo, its colours tint the visuals, and lyrics appear when they're known. ⏩ and ⏪ on the remote change station.
- **My PC over Wi-Fi:** music from your PC (Spotify, YouTube, anything). Run `pulsewave-link.py` on the PC. Only the sound's levels travel to the TV, not the music: listen on the PC's speakers, or connect the PC to the TV over HDMI to hear it from the TV.
- **Demos:** the built-in tracks.

## Install it on the TV

It's free and takes about 15 minutes the first time. You need the TV and a PC on the same network.

1. **Make an LG developer account** at [webostv.developer.lge.com](https://webostv.developer.lge.com) (Sign in → Create account). It's free.
2. **On the TV,** open the **LG Content Store**, search for **Developer Mode** and install it. Open it, sign in with that account and switch **Dev Mode Status** on. The TV restarts.
3. Open **Developer Mode** again and switch **Key Server** on. Leave it open: it shows the TV's **IP address** and a **passphrase** (6 letters and numbers).
4. **On the PC,** install **webOS Dev Manager** (free): download the installer from [its releases page](https://github.com/webosbrew/dev-manager-desktop/releases) (on Windows, the `.msi` or `.exe` file).
5. In webOS Dev Manager, **add your TV**: type the TV's IP address and the passphrase from step 3.
6. Open the **Apps** tab, click **Install**, and pick `tv/dist/com.pulsewave.tv_1.5.0_all.ipk` from this repository. On GitHub, open that file and click the download button.
7. On the TV, **Pulsewave** is now in your apps list (press the Home button and scroll to the end). You can move it forward in the list.

**Developer Mode has a time limit.** The Developer Mode app shows the time left: press **Extend** there now and then. Newer versions start at about 1,000 hours; some older guides mention 50. If it runs out, the TV removes the app, and you install it again from step 6.

With the webOS command-line tools instead (`npm install -g @webos-tools/cli`):

```
ares-setup-device                      # add the TV: its IP address, port 9922, user prisoner
ares-novacom --device tv --getkey      # type the passphrase the Developer Mode app shows
ares-install --device tv tv/dist/com.pulsewave.tv_1.5.0_all.ipk
```

## Your PC over Wi-Fi

1. On the PC, double-click `tv/pulsewave-link.py` (Python 3 needed, like `pulsewave.py`). If it opens in Notepad, open a command prompt in that folder and type `py pulsewave-link.py`.
2. The first time, Windows asks whether Python may use the network: tick **Private networks** and click **Allow**.
3. In the browser page that opens, press **Share my PC's sound**, choose **Entire screen** and switch on **Share system audio**. Play music on the PC.
4. On the TV, choose **My PC over Wi-Fi**, type the address and the 4-digit **code** the page and the black window show (for example `192.168.1.23` and `4821`), and press **Connect**. The TV remembers both for next time.

The code keeps other devices on your network from connecting: the PC keeps the same code between runs (in `.pulsewave-link-code` in your user folder; delete it for a new one), and a device that types 5 wrong codes in a minute has to wait. Only sound levels go to the TV, never the music itself.

Keep the black window and the browser tab open. A guest Wi-Fi often stops devices from seeing each other, so use your normal network. It uses port 8790 (or the next free one, which the page then shows as part of the address).

## The remote

| Button | What it does |
|---|---|
| ◀ ▶ | Change the visual (when the controls are hidden), like the arrows on the website |
| ▲ ▼ | Change the colours |
| OK | Show the controls. Then the arrows move between them, OK presses, ◀ ▶ move sliders |
| BACK | Close a menu, then hide the controls. Press it twice to leave Pulsewave |
| CH ▲ ▼ | Change the category (Electronic, Techno, Calm…) |
| Red | Auto on or off |
| Green | Colours menu |
| Yellow | Background menu |
| Blue | Lyrics menu |
| ▶ ❚❚ | Play or pause |
| ⏩ ⏪ | Next or previous station, demo or song |
| ■ | Back to the start screen (sources) |

The Magic Remote's pointer works too: point and click like a mouse.

## Try it without installing

The TV's own web browser can open `https://aymenbjr.github.io/pulsewave/tv/app/`. Radio and the demos work there. **My PC over Wi-Fi** only works in the installed app, because a secure web page isn't allowed to connect to the PC on your home network.

## Good to know

- **Smoothness:** TVs have slower graphics than computers, so the app runs at 1280×720 and the TV scales it to the screen. If a visual still can't keep up, it's drawn at a lower resolution until you restart the app.
- **Screen dimming:** while music plays, the app keeps a tiny invisible video running so the TV doesn't dim or start its screensaver. I couldn't test that this works on a real TV. If the screen still dims, turn off *Screen Saver* in the TV's OLED care settings.
- **Not included:** Spotify sign-in and song control, YouTube and SoundCloud players, the microphone, files from a USB stick, and taking the sound from HDMI, Bluetooth or the TV's own apps.

## Rebuilding

After changing `index.html`, run `python3 tools/make_tv.py` from the repository root. It needs Node.js with esbuild (`npm install -g esbuild`) and Pillow for the icons (`pip install pillow`). It rewrites `tv/app/`, and with the webOS command-line tools installed it also rebuilds `tv/dist/*.ipk`.

Radio stations and their logos are © SomaFM and its artists; Pulsewave only plays SomaFM's public streams. If you enjoy them, consider supporting SomaFM at somafm.com/support.
