#!/usr/bin/env python3
"""Build the Android app (android/).

- copies the current index.html into the app, as the copy it opens when there's no connection
- draws the launcher icons from icons/
- builds a signed release APK into android/dist/ (and an .aab for the Play Store with --bundle)

Signing: give the keystore in ~/.gradle/gradle.properties (PULSEWAVE_KEYSTORE, PULSEWAVE_KEYSTORE_PASSWORD,
PULSEWAVE_KEY_ALIAS, PULSEWAVE_KEY_PASSWORD), never in this repository. Needs the Android SDK (ANDROID_HOME) and Java 17+.
"""
import os, re, shutil, subprocess, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AND = os.path.join(ROOT, 'android')
MAIN = os.path.join(AND, 'app', 'src', 'main')

def version():
    g = open(os.path.join(AND, 'app', 'build.gradle'), encoding='utf-8').read()
    return re.search(r"versionName '([^']+)'", g).group(1)

def copy_page():
    page = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    page = re.sub(r'<link rel="manifest"[^>]*>\s*', '', page)        # no install prompt inside the app
    os.makedirs(os.path.join(MAIN, 'assets'), exist_ok=True)
    open(os.path.join(MAIN, 'assets', 'index.html'), 'w', encoding='utf-8').write(page)

def icons():
    src = Image.open(os.path.join(ROOT, 'icons', 'icon-512.png')).convert('RGBA')
    for d, px in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
        out = os.path.join(MAIN, 'res', 'mipmap-' + d)
        os.makedirs(out, exist_ok=True)
        src.resize((px, px), Image.LANCZOS).save(os.path.join(out, 'ic_launcher.png'))

def build(bundle):
    gradle = os.path.join(AND, 'gradlew') if os.path.exists(os.path.join(AND, 'gradlew')) else 'gradle'
    tasks = ['assembleRelease'] + (['bundleRelease'] if bundle else [])
    subprocess.run([gradle, '--no-daemon', '-q'] + tasks, cwd=AND, check=True)
    dist = os.path.join(AND, 'dist'); os.makedirs(dist, exist_ok=True)
    v = version()
    apk = os.path.join(AND, 'app', 'build', 'outputs', 'apk', 'release', 'app-release.apk')
    if not os.path.exists(apk):
        sys.exit('No signed APK: set PULSEWAVE_KEYSTORE… in ~/.gradle/gradle.properties (see the README).')
    shutil.copy(apk, os.path.join(dist, f'pulsewave-{v}.apk')); print('wrote', f'android/dist/pulsewave-{v}.apk')
    if bundle:
        aab = os.path.join(AND, 'app', 'build', 'outputs', 'bundle', 'release', 'app-release.aab')
        shutil.copy(aab, os.path.join(dist, f'pulsewave-{v}.aab')); print('wrote', f'android/dist/pulsewave-{v}.aab')

if __name__ == '__main__':
    copy_page(); icons()
    if '--no-build' not in sys.argv: build('--bundle' in sys.argv)
