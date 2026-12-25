// Writes the list of sound moments (taps, slide-ins, chimes) and scene start times from the film page.
const { openFilm } = require('./page.js'); const fs = require('fs');
(async () => {
  const shape = process.argv[2] || 'wide', { browser, page } = await openFilm(shape);
  const out = await page.evaluate(() => ({ sounds: window.SOUNDS.slice().sort((a, b) => a.t - b.t), scenes: SCENES.map(s => ({ id: s.id, from: s.from, to: s.to })), rows: CUES, music: FILM.music, start: FILM.start_sound }));
  fs.writeFileSync(`sound/events-${shape}.json`, JSON.stringify(out));
  const n = {}; out.sounds.forEach(s => { n[s.kind] = (n[s.kind] || 0) + 1; }); console.log(JSON.stringify(n), out.scenes.map(s => s.from.toFixed(2)).join(' '), 'end', out.scenes.at(-1).to.toFixed(2));
  await browser.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
