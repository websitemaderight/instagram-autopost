// Writes the list of sound moments (taps, slide-ins, chimes) and scene start times from the film page.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await (await b.newContext({ viewport: { width: 1920, height: 1080 } })).newPage();
  p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  const shape = process.argv[2] || 'wide';
  await p.goto('file://' + path.resolve(__dirname, 'stage/stage.html') + '?shape=' + shape); await p.evaluate(() => window.whenReady());
  const out = await p.evaluate(() => ({ sounds: window.SOUNDS.slice().sort((a, b) => a.t - b.t), scenes: SCENES.map(s => ({ id: s.id, from: s.from, to: s.to })), rows: CUES, music: FILM.music }));
  fs.writeFileSync(`sound/events-${shape}.json`, JSON.stringify(out));
  const n = {}; out.sounds.forEach(s => { n[s.kind] = (n[s.kind] || 0) + 1; }); console.log(JSON.stringify(n), out.scenes.map(s => s.from.toFixed(2)).join(' '), 'end', out.scenes.at(-1).to.toFixed(2));
  await b.close();
})();
