// Draws the two model figures from the display model's 1:35 STL files.
//
//   npm install three@0.160.0 playwright        (once, in this folder)
//   node render.js <folder with the STL files> <output folder>
//   python3 compose.py <output folder> ../      (adds the labels and writes the figures)
//
// The STL files are the model's print files; each is saved with its corner at the origin. PLACE puts every part
// back where the CAD script (winglet_model.py, at 1:25, scaled by 25/35) builds it, so the tips meet the wing.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [meshDir, outDir] = process.argv.slice(2);
const K = 25 / 35;
// corner (minimum x, y, z) of each part in the CAD script's frame, in mm at 1:35
const PLACE = {
  Wing_Section: [0, -14.3, -3.4],
  Tip1_Plain: [50.0, 95.7, -2.0],
  Tip2_WingtipFence_A320ceo: [45.0, 95.7, -14.3],
  Tip3_BlendedWinglet_737: [50.0, 95.7, -2.0],
  Tip4_Sharklet_A320: [50.0, 95.7, -2.6],
  Tip5_RakedWingtip_777: [50.0, 95.7, -2.0],
  Tip6_SplitScimitar_737: [50.0, 95.7, -19.1],
  Tip7_Winglet_A350: [50.0, 95.7, -2.0],
  Display_Stand: [0, 0, 0],
};
// where the stand holds the wing (the CAD script's STAND_X_OFF, STAND_BLOCK_Y, STAND_WING_Z, at 1:35)
const ON_STAND = [20 * K, 24 * K, 45 * K];
const add = (a, b) => a.map((v, i) => v + b[i]);

const WING = '#C9CCD1', TIP = '#C0A062', STAND = '#2A3446';
const TIPS = Object.keys(PLACE).filter(n => n.startsWith('Tip'));
const jobs = [];
for (const t of TIPS) {
  const meshes = [{ f: 'Wing_Section', c: WING, off: PLACE.Wing_Section }, { f: t, c: TIP, rough: 0.35, metal: 0.25, off: PLACE[t] }];
  // the three largest tips are always in the frame (hidden), so every picture has the same camera and scale
  for (const o of ['Tip7_Winglet_A350', 'Tip5_RakedWingtip_777', 'Tip6_SplitScimitar_737'])
    if (o !== t) meshes.push({ f: o, c: TIP, hidden: true, off: PLACE[o] });
  jobs.push({ out: `tip-${t}.png`, w: 1100, h: 900, az: 232, el: 30, fill: 0.78, sun: [-1.8, 3, -0.6], meshes });
}
jobs.push({ out: 'assembled.png', w: 3000, h: 2000, az: 305, el: 20, fill: 0.84, meshes: [
  { f: 'Display_Stand', c: STAND, rough: 0.6, off: PLACE.Display_Stand },
  { f: 'Wing_Section', c: WING, off: add(PLACE.Wing_Section, ON_STAND) },
  { f: 'Tip4_Sharklet_A320', c: TIP, rough: 0.35, metal: 0.25, off: add(PLACE.Tip4_Sharklet_A320, ON_STAND) },
] });

const SERVE = { '/render.html': path.join(__dirname, 'render.html') };
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader'] });
  const page = await browser.newPage();
  await page.route('http://render.local/**', route => {
    const p = decodeURIComponent(new URL(route.request().url()).pathname);
    let file = SERVE[p];
    if (!file && p.startsWith('/three/')) file = path.join(__dirname, 'node_modules', p);
    if (!file && p.startsWith('/meshes/')) file = path.join(meshDir, path.basename(p));
    if (!file || !fs.existsSync(file)) return route.fulfill({ status: 404, body: '' });
    route.fulfill({ status: 200, body: fs.readFileSync(file),
      contentType: file.endsWith('.html') ? 'text/html' : file.endsWith('.js') ? 'text/javascript' : 'application/octet-stream' });
  });
  page.on('console', m => { if (m.type() === 'error') console.log('page error:', m.text()); });
  for (const j of jobs) {
    await page.setViewportSize({ width: j.w, height: j.h });
    await page.goto('http://render.local/render.html?n=' + Date.now() + '#' + encodeURIComponent(JSON.stringify(j)));
    await page.waitForFunction('window.DONE === true', null, { timeout: 180000 });
    await page.screenshot({ path: path.join(outDir, j.out) });
    console.log('drew', j.out);
  }
  await browser.close();
})();
