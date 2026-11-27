// PDF-каталог FITSIZ в стиле FITSIZ Design System 2027.
// Источник вёрстки — products/catalog/print.html (собирает tools/build_catalog.py).
//
//   npm i --no-save playwright-core@1.49.1
//   node tools/render_catalog_pdf.mjs [путь к Chrome или Chromium]
import { chromium } from 'playwright-core';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const CHROME = process.argv[2] || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const OUT = path.join(ROOT, 'exports', 'FITSIZ-catalog-2027.pdf');

const browser = await chromium.launch({ executablePath: CHROME, headless: true, args: ['--allow-file-access-from-files'] });
const page = await browser.newPage();
const failed = [];
page.on('requestfailed', (r) => failed.push(r.url()));
await page.goto(pathToFileURL(path.join(ROOT, 'products/catalog/print.html')).href, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
if (failed.length) throw new Error('Не загрузилось: ' + failed.join(', '));
await page.pdf({ path: OUT, format: 'A4', landscape: true, printBackground: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
await browser.close();
console.log(path.relative(ROOT, OUT));
