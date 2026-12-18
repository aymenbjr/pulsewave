// Draw the app icons (PNG) from the Pulsewave waveform mark, for the installable app and the Play Store.
//   NODE_PATH=$(npm root -g) node tools/make_icons.js      (needs Playwright with Chromium)
const { chromium } = require('playwright');
const path = require('path');
const OUT = path.join(__dirname, '..', 'icons');
const BARS = [10, 26, 46, 58, 46, 72, 100, 74, 48, 56, 40, 26, 10];
function svg(size, { round, safe }) {
  const pad = size * (1 - safe) / 2, w = size - pad * 2, step = w / BARS.length, bw = step * 0.5, cy = size / 2, hmax = w * 0.62;
  const bars = BARS.map((h, i) => { const bh = Math.max(bw, h / 100 * hmax); return `<rect x="${(pad + i * step + (step - bw) / 2).toFixed(2)}" y="${(cy - bh / 2).toFixed(2)}" width="${bw.toFixed(2)}" height="${bh.toFixed(2)}" rx="${(bw / 2).toFixed(2)}"/>`; }).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}">
  <defs><radialGradient id="bg" cx="50%" cy="42%" r="75%"><stop offset="0" stop-color="#1c1038"/><stop offset="1" stop-color="#05010d"/></radialGradient>
  <linearGradient id="g" gradientUnits="userSpaceOnUse" x1="${pad.toFixed(1)}" x2="${(size - pad).toFixed(1)}" y1="0" y2="0"><stop offset="0" stop-color="#d946ef"/><stop offset=".35" stop-color="#a855f7"/><stop offset=".6" stop-color="#6366f1"/><stop offset=".8" stop-color="#3b82f6"/><stop offset="1" stop-color="#22d3ee"/></linearGradient>
  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${(size * 0.012).toFixed(1)}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
  <rect width="${size}" height="${size}" rx="${round ? size * 0.22 : 0}" fill="url(#bg)"/>
  <g fill="url(#g)" filter="url(#glow)">${bars}</g></svg>`;
}
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const [name, size, opt] of [['icon-192.png', 192, { round: true, safe: 0.74 }], ['icon-512.png', 512, { round: true, safe: 0.74 }],
    ['maskable-512.png', 512, { round: false, safe: 0.56 }], ['apple-touch-icon.png', 180, { round: false, safe: 0.66 }], ['play-store-512.png', 512, { round: false, safe: 0.7 }]]) {
    await p.setViewportSize({ width: size, height: size });
    await p.setContent(`<html><body style="margin:0;background:transparent">${svg(size, opt)}</body></html>`);
    await p.screenshot({ path: path.join(OUT, name), omitBackground: true, clip: { x: 0, y: 0, width: size, height: size } });
    console.log('wrote icons/' + name);
  }
  await b.close();
})();
