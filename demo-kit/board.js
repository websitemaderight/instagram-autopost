// The storyboard: real frames of the film for every line of the script, with its voice and on-screen words, in one page.
// node board.js [wide|tall]   -> board/index.html (self-contained, ready to publish) and board/*.jpg
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const read = f => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
(async () => {
  const shape = process.argv[2] || 'wide', cues = read('voice/cues.json'), film = read('film.json');
  const [W, H] = shape === 'tall' ? [1080, 1920] : [1920, 1080], out = path.join(__dirname, 'board'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await (await b.newContext({ viewport: { width: W, height: H } })).newPage();
  p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  await p.goto('file://' + path.resolve(__dirname, 'stage/stage.html') + '?shape=' + shape); await p.evaluate(() => window.whenReady());
  const thumb = await (await b.newContext({ viewport: { width: W / 2, height: H / 2 } })).newPage();
  let html = '', last = null, n = 0;
  for (const c of cues) {
    if (c.scene !== last) { html += `${last === null ? '' : '</section>'}<section><h2>${esc(c.title)}</h2>`; last = c.scene; }
    const d = c.end - c.start, at = d > 3.5 ? [0.38, 0.9] : [0.75]; let shots = '';
    for (const x of at) {
      const t = c.start + d * x; await p.evaluate(t => window.setT(t), t);
      const big = await p.screenshot({ type: 'jpeg', quality: 90 });
      await thumb.setContent(`<body style="margin:0"><img style="width:100vw;display:block" src="data:image/jpeg;base64,${big.toString('base64')}">`); await thumb.evaluate(() => document.images[0].decode());
      const small = await thumb.screenshot({ type: 'jpeg', quality: 78 }); n++;
      fs.writeFileSync(path.join(out, `s${String(c.scene).padStart(2, '0')}-r${c.row}-${'ab'[at.indexOf(x)]}.jpg`), small);
      shots += `<img alt="${esc(c.picture)}" src="data:image/jpeg;base64,${small.toString('base64')}">`;
    }
    const time = `${Math.floor(c.start / 60)}:${String(Math.floor(c.start % 60)).padStart(2, '0')}`;
    html += `<article><div class="shots">${shots}</div><p class="voice" lang="hi"><b>${c.scene}.${c.row} · ${time}</b> ${esc(c.text)}</p><p class="screen">On screen: ${esc(c.screen)}</p></article>`;
  }
  await b.close();
  const title = `${film.name} demo video storyboard`;
  fs.writeFileSync(path.join(out, 'index.html'), `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${esc(title)}</title><style>
:root{color-scheme:light}*{box-sizing:border-box}body{margin:0;background:#F9F8F3;color:#10231F;font:400 17px/1.55 "DM Sans","Noto Sans Devanagari",system-ui,sans-serif}main{max-width:1180px;margin:0 auto;padding:40px 20px 96px}
h1,h2{font-family:"Instrument Serif",Georgia,serif;font-weight:400;line-height:1.05;text-wrap:balance}h1{font-size:clamp(38px,7vw,68px);margin:0 0 24px}h2{font-size:34px;margin:56px 0 16px}article{margin:0 0 32px}
.shots{display:flex;gap:12px;flex-wrap:wrap}.shots img{flex:0 1 ${shape === 'tall' ? '260px' : '560px'};min-width:0;max-width:100%;border-radius:10px;box-shadow:0 0 0 1px rgba(16,35,31,.12)}p{margin:10px 0 0;max-width:70ch}.voice b{color:#006B54;font-variant-numeric:tabular-nums}.screen{color:#51635D;margin-top:2px}
</style></head><body><main><h1>${esc(title)}</h1>${html}</section></main></body></html>`);
  console.log(n, 'frames, board/index.html', (fs.statSync(path.join(out, 'index.html')).size / 1e6).toFixed(1), 'MB');
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
