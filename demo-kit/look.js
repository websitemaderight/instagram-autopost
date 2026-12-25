// Draws single frames of the film at the times given, to look at before any long render.
// node look.js wide 1.5,6.2,9 [outdir] [only-scenes]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const shape = process.argv[2] || 'wide'; const times = (process.argv[3] || '1').split(',').map(Number); const out = process.argv[4] || 'frames'; const only = process.argv[5] || '';
  fs.mkdirSync(out, { recursive: true });
  const [W, H] = shape === 'tall' ? [1080, 1920] : [1920, 1080];
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await (await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 })).newPage();
  p.on('pageerror', e => console.log('PAGE ERROR', e.message, (e.stack || '').split('\n').slice(1, 3).join(' | '))); p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text().slice(0, 200)); });
  await p.goto('file://' + path.resolve(__dirname, 'stage/stage.html') + '?shape=' + shape + (only ? '&only=' + only : ''));
  await p.evaluate(() => window.whenReady());
  for (const t of times) {
    await p.evaluate(t => window.setT(t), t);
    await p.screenshot({ path: `${out}/${shape}-${t.toFixed(2).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 86 });
  }
  console.log('drew', times.length, 'frames'); await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
