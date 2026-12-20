import fs from 'node:fs/promises';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';
import { build } from 'esbuild';
import chromiumModule from '@sparticuz/chromium';
import { chromium as playwright } from 'playwright-core';

const here = path.dirname(fileURLToPath(import.meta.url));
const repo = path.resolve(here, '../../..');
const sourceGlb = process.env.SUNFALL_SOURCE_GLB || path.join(repo, 'assets/sources/cesium-man/CesiumMan.glb');
const requireAnimation = process.env.SUNFALL_REQUIRE_ANIMATION !== 'false';
const output = process.env.SUNFALL_PROBE_OUT || path.join(os.tmpdir(), 'sunfall browser probe_日本');
await fs.mkdir(output, { recursive: true });
const htmlPath = path.join(output, 'SUNFALL P0 offline_日本.html');
const glb = await fs.readFile(sourceGlb);
const result = await build({
  entryPoints: [path.join(here, 'app.js')],
  bundle: true,
  write: false,
  format: 'iife',
  platform: 'browser',
  target: ['chrome120'],
  minify: true,
});
const js = result.outputFiles[0].text;
const html = `<!doctype html><html><head><meta charset="utf-8"><title>SUNFALL P0 offline WebGL2 probe</title>
<style>html,body{margin:0;background:#101319}canvas{display:block;width:960px;height:540px}</style></head>
<body><canvas id="game" width="960" height="540"></canvas>
<script>window.SUNFALL_EMBEDDED_GLB='${glb.toString('base64')}';window.SUNFALL_REQUIRE_ANIMATION=${requireAnimation};</script>
<script>${js}</script></body></html>`;
await fs.writeFile(htmlPath, html);

const chromium = chromiumModule;
const executablePath = await chromium.executablePath();
const browser = await playwright.launch({
  executablePath,
  headless: true,
  args: [...chromium.args, '--enable-webgl', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
});
const externalRequests = [];
const pageErrors = [];
try {
  const context = await browser.newContext({ viewport: { width: 960, height: 540 }, offline: true });
  const page = await context.newPage();
  page.on('request', (request) => {
    if (!['file:', 'data:', 'blob:', 'about:'].some((prefix) => request.url().startsWith(prefix))) externalRequests.push(request.url());
  });
  page.on('pageerror', (error) => pageErrors.push(String(error)));
  page.on('request', (request) => {
    if (!['file:', 'data:', 'blob:', 'about:'].some((prefix) => request.url().startsWith(prefix))) request.abort().catch(() => {});
  });
  await page.goto(new URL(`file://${htmlPath}`).href, { waitUntil: 'load', timeout: 30000 });
  await page.waitForFunction(() => ['ready', 'failed'].includes(document.documentElement.dataset.probe), { timeout: 30000 });
  const report = await page.evaluate(() => ({
    state: document.documentElement.dataset.probe,
    data: window.SUNFALL_PROBE_REPORT || null,
    error: window.SUNFALL_PROBE_ERROR || null,
  }));
  await page.screenshot({ path: path.join(output, 'browser-frame.png') });
  const verification = {
    status: report.state === 'ready' && externalRequests.length === 0 && pageErrors.length === 0 ? 'PASS' : 'FAIL',
    browser: await browser.version(),
    sourceGlb: path.basename(sourceGlb),
    sourceGlbBytes: glb.byteLength,
    sourceGlbSha256: (await import('node:crypto')).createHash('sha256').update(glb).digest('hex'),
    requireAnimation,
    renderer: report.data?.renderer || null,
    fileUrl: new URL(`file://${htmlPath}`).href,
    offline: true,
    externalRequests,
    pageErrors,
    application: report.data,
    applicationError: report.error,
    htmlBytes: Buffer.byteLength(html),
    htmlSha256: (await import('node:crypto')).createHash('sha256').update(html).digest('hex'),
  };
  await fs.writeFile(path.join(output, 'browser-verification.json'), JSON.stringify(verification, null, 2) + '\n');
  console.log(JSON.stringify(verification, null, 2));
  if (verification.status !== 'PASS') process.exitCode = 1;
  await context.close();
} finally {
  await browser.close();
}
