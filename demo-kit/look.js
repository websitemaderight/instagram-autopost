// Draws single frames of the film at the times given, to look at before any long render.
// node look.js wide 1.5,6.2,9 [outdir] [only-scenes]
const { openFilm } = require('./page.js'); const fs = require('fs');
(async () => {
  const shape = process.argv[2] || 'wide'; const times = (process.argv[3] || '1').split(',').map(Number); const out = process.argv[4] || 'frames'; const only = process.argv[5] || '';
  fs.mkdirSync(out, { recursive: true });
  const { browser, page: p } = await openFilm(shape, only);
  for (const t of times) {
    await p.evaluate(t => window.setT(t), t);
    await p.screenshot({ path: `${out}/${shape}-${t.toFixed(2).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 86 });
  }
  console.log('drew', times.length, 'frames'); await browser.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
