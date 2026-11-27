// FITSIZ Design System 2027: OG-обложки, аватары и крупные иконки в новой палитре.
// Знак не перерисовывается: в HTML подставляются готовые PNG из brand/logos, фон — токены 2027.
//
//   npm i --no-save playwright-core@1.49.1
//   node tools/render_brand_assets.mjs [путь к Chrome или Chromium]
//
// Затем: python3 tools/build_brand_assets.py --manifest-only && python3 tools/build_brand_assets.py --check
import { chromium } from 'playwright-core';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
import os from 'node:os';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const url = (p) => pathToFileURL(path.join(ROOT, p)).href;
const OUT = (p) => path.join(ROOT, 'brand/logos', p);
const CHROME = process.argv[2] || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const AURORA_DARK = 'radial-gradient(45% 55% at 15% 20%, rgba(66,186,26,.55), transparent 70%), radial-gradient(50% 60% at 85% 15%, rgba(123,92,255,.70), transparent 70%), radial-gradient(45% 50% at 60% 95%, rgba(34,184,207,.30), transparent 70%), #0B0B12';
const AURORA_LIGHT = 'radial-gradient(45% 55% at 15% 20%, rgba(143,235,112,.70), transparent 70%), radial-gradient(50% 60% at 85% 15%, rgba(179,161,255,.85), transparent 70%), radial-gradient(45% 50% at 60% 95%, rgba(34,184,207,.30), transparent 70%), #F3F5F2';
const UV = 'linear-gradient(135deg, #9A82FF 0%, #7B5CFF 45%, #5236C2 100%)';
const ICON_AURORA = 'radial-gradient(70% 70% at 20% 20%, #42BA1A, transparent 70%), radial-gradient(70% 70% at 90% 90%, #7B5CFF, transparent 70%), #121212';

const fonts = `@font-face{font-family:"Russo One";src:url("${url('design-system/fonts/russo-one/RussoOne-Regular.woff2')}") format("woff2")}
@font-face{font-family:"Inter";font-weight:400;src:url("${url('design-system/fonts/inter/Inter-Regular.woff2')}") format("woff2")}`;

const LOGO_DARK = url('brand/logos/primary/fitsiz-logo-color-on-dark@4x.png');
const LOGO_LIGHT = url('brand/logos/primary/fitsiz-logo-color-on-light@4x.png');
const MONO_DARK = url('brand/logos/monogram/fs-monogram-color-on-dark-1024.png');

function og({ bg, color, logo, h, s, mask, pill }) {
  return `<!doctype html><html><head><meta charset="utf-8"><style>${fonts}
html,body{margin:0;width:1200px;height:630px;overflow:hidden}
.og{position:relative;width:1200px;height:630px;overflow:hidden;background:${bg};color:${color};font-family:Inter,sans-serif}
.in{position:absolute;top:44px;bottom:44px;left:72px;right:72px;display:grid;grid-template-rows:auto 1fr auto}
.lg{height:84px;width:auto}
.h{font-family:"Russo One";text-transform:uppercase;font-size:74px;line-height:1;align-self:end;max-width:70%}
.s{font-size:26px;opacity:.75;margin-top:19px}
.mask{position:absolute;right:-48px;bottom:-63px;width:552px;filter:drop-shadow(0 36px 36px rgba(0,0,0,.4))}
.pill{position:absolute;right:72px;top:50px;padding:12px 24px;border-radius:99px;font-size:22px;background:rgba(255,255,255,.2);color:#fff}
</style></head><body><div class="og"><div class="in"><img class="lg" src="${logo}"><span class="h">${h}</span><span class="s">${s}</span></div>
${mask ? `<img class="mask" src="${mask}">` : ''}${pill ? `<span class="pill">${pill}</span>` : ''}</div></body></html>`;
}

function square({ size, bg, mark, width }) {
  return `<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;width:${size}px;height:${size}px;overflow:hidden}
.s{width:${size}px;height:${size}px;background:${bg};display:grid;place-items:center}
.s img{width:${width * 100}%;height:auto}
</style></head><body><div class="s"><img src="${mark}"></div></body></html>`;
}

const jobs = [
  ['og/og-dark-aurora-1200x630.png', 1200, 630, og({ bg: AURORA_DARK, color: '#fff', logo: LOGO_DARK, h: 'Видишь лучше. Варишь точнее.', s: 'fitsiz.ru', mask: url('media/previews/shared/helmet-side-daf0c62daa21.webp') })],
  ['og/og-light-aurora-1200x630.png', 1200, 630, og({ bg: AURORA_LIGHT, color: '#121212', logo: LOGO_LIGHT, h: 'Маски-хамелеоны FITSIZ', s: 'Каталог для дилеров', mask: url('media/previews/shared/helmet-three-quarter-74cb9e02cc5f.webp') })],
  ['og/og-app-uv-1200x630.png', 1200, 630, og({ bg: UV, color: '#fff', logo: LOGO_DARK, h: 'FITSIZ.APP', s: 'Настрой маску с телефона', pill: 'Android · RuStore' })],
];
for (const s of [400, 800, 1080]) {
  jobs.push([`social/avatar-aurora-${s}.png`, s, s, square({ size: s, bg: ICON_AURORA, mark: MONO_DARK, width: 0.56 })]);
  jobs.push([`social/avatar-uv-${s}.png`, s, s, square({ size: s, bg: UV, mark: MONO_DARK, width: 0.56 })]);
}
jobs.push(['favicon/apple-touch-icon-aurora.png', 180, 180, square({ size: 180, bg: ICON_AURORA, mark: MONO_DARK, width: 0.70 })]);
jobs.push(['favicon/android-chrome-192-aurora.png', 192, 192, square({ size: 192, bg: ICON_AURORA, mark: MONO_DARK, width: 0.70 })]);
jobs.push(['favicon/android-chrome-512-aurora.png', 512, 512, square({ size: 512, bg: ICON_AURORA, mark: MONO_DARK, width: 0.70 })]);
jobs.push(['favicon/maskable-512-aurora.png', 512, 512, square({ size: 512, bg: ICON_AURORA, mark: MONO_DARK, width: 0.60 })]);

const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'fitsiz-brand-'));
const browser = await chromium.launch({ executablePath: CHROME, headless: true, args: ['--allow-file-access-from-files'] });
for (const [out, w, h, html] of jobs) {
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  const failed = [];
  page.on('requestfailed', (r) => failed.push(r.url()));
  const tmp = path.join(TMP, path.basename(out) + '.html');
  fs.writeFileSync(tmp, html);
  await page.goto(pathToFileURL(tmp).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(200);
  await page.screenshot({ path: OUT(out) });
  if (failed.length) throw new Error(`${out}: не загрузилось ${failed.join(', ')}`);
  console.log(out, `${w}×${h}`);
  await page.close();
}
await browser.close();
fs.rmSync(TMP, { recursive: true, force: true });
