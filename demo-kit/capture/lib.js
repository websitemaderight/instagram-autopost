// Helpers for filming a website as sharp stills. Film the dashboard only on a private copy of the website, never the live one.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..'), STILLS = path.join(ROOT, 'stage/stills');
const FILM = JSON.parse(fs.readFileSync(path.join(ROOT, 'film.json'), 'utf8'));
const B = process.env.FILM_URL || FILM.url;   // FILM_URL=http://127.0.0.1:4321 films a private copy instead of the live site
const phone = (b, dsf = 3) => b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: dsf, isMobile: true, hasTouch: true, locale: 'en-IN', timezoneId: 'Asia/Kolkata' });
const tablet = (b, dsf = 2) => b.newContext({ viewport: { width: 820, height: 1180 }, deviceScaleFactor: dsf, isMobile: true, hasTouch: true, locale: 'en-IN', timezoneId: 'Asia/Kolkata' });
const laptop = (b, dsf = 2) => b.newContext({ viewport: { width: 1440, height: 810 }, deviceScaleFactor: dsf, locale: 'en-IN', timezoneId: 'Asia/Kolkata' });
/** Loads every picture on the page, also the ones a browser would only load on scrolling. */
const loadPictures = p => p.evaluate(async () => {
  document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; });
  await Promise.all([...document.images].map(i => i.complete ? null : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 8000); })));
  await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
  await document.fonts.ready;
});
/** Things that would spoil a still: the typing caret, half-way animations, and whatever film.json lists in `hide`
 * (selectors of pop-ups that arrive on a timer). */
const QUIET = '*, *::before, *::after { caret-color: transparent !important; } ' + (FILM.hide || []).map(h => `${h} { display: none !important; }`).join(' ');
const TILE = 12000; // tallest picture, in device pixels, saved as one file
/**
 * Saves a still and, beside it, where the named parts sit (CSS pixels from the top of the page).
 * `fixed` names parts that stay put while the page scrolls (a top bar, a bottom bar, a floating icon): each is saved as
 * its own see-through picture `<name>--<key>.png` with its place on the screen, and left out of the page still.
 * A very tall page is saved in slices, listed in the notes as `tiles`.
 */
async function snap(p, name, { full = false, boxes = {}, fixed = {}, clip, popups = false, keepScroll = false } = {}) {
  if (!popups) await p.addStyleTag({ content: QUIET });
  // a whole-page still starts from the top, so bars that stick while scrolling sit in their first place
  if (full && !keepScroll) { await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(350); }
  await loadPictures(p);
  const measure = sel => p.evaluate(sel => {
    const out = {};
    for (const [k, s] of Object.entries(sel)) {
      let e = null; try { e = document.querySelector(s); } catch (_) {}
      if (e) { const r = e.getBoundingClientRect(); if (r.width && r.height) out[k] = { x: r.x, y: r.y, w: r.width, h: r.height }; }
    }
    return { scrollY: window.scrollY, pageHeight: document.documentElement.scrollHeight, vw: innerWidth, vh: innerHeight, dsf: devicePixelRatio, out };
  }, sel);
  const m = await measure(boxes);
  const meta = { scrollY: m.scrollY, pageHeight: m.pageHeight, vw: m.vw, vh: m.vh, dsf: m.dsf, full, boxes: {}, fixed: {} };
  for (const [k, b] of Object.entries(m.out)) meta.boxes[k] = { ...b, y: b.y + m.scrollY };
  for (const k of Object.keys(boxes)) if (!meta.boxes[k]) console.log(`  (${name}: no box for ${k})`);
  const f = (await measure(fixed)).out;
  if (full && Object.keys(f).length) {
    // where each bar comes to rest once the page has scrolled under it
    await p.evaluate(() => window.scrollTo(0, 400)); await p.waitForTimeout(350);
    const rest = (await measure(fixed)).out;
    for (const k in f) if (rest[k] && rest[k].y < f[k].y) f[k].stick = Math.max(0, rest[k].y);
    await p.evaluate(y => window.scrollTo(0, y), m.scrollY); await p.waitForTimeout(350);
  }
  for (const [k, sel] of Object.entries(fixed)) {
    if (!f[k]) continue;
    const style = await p.addStyleTag({ content: `html, body { background: transparent !important } body * { visibility: hidden !important } ${sel}, ${sel} * { visibility: visible !important }` });
    await p.screenshot({ path: `${STILLS}/${name}--${k}.png`, omitBackground: true, clip: { x: Math.max(0, f[k].x), y: Math.max(0, f[k].y), width: Math.min(f[k].w, m.vw), height: Math.min(f[k].h, m.vh - Math.max(0, f[k].y)) } });
    await style.evaluate(e => e.remove());
    meta.fixed[k] = f[k];
  }
  const hide = Object.keys(meta.fixed).length ? await p.addStyleTag({ content: Object.keys(meta.fixed).map(k => `${fixed[k]} { visibility: hidden !important }`).join(' ') }) : null;
  const slice = Math.floor(TILE / m.dsf);
  if (full && !clip && m.pageHeight > slice) {
    meta.tiles = [];
    for (let y = 0, i = 0; y < m.pageHeight; y += slice, i++) {
      const h = Math.min(slice, m.pageHeight - y), file = i ? `${name}~${i}.png` : `${name}.png`;
      await p.screenshot({ path: `${STILLS}/${file}`, fullPage: true, clip: { x: 0, y, width: m.vw, height: h } });
      meta.tiles.push({ y, h, file });
    }
  } else await p.screenshot({ path: `${STILLS}/${name}.png`, fullPage: full, clip });
  if (hide) await hide.evaluate(e => e.remove());
  fs.writeFileSync(`${STILLS}/${name}.json`, JSON.stringify(meta));
  return meta;
}
/**
 * A home banner that plays a video. Saves the banner's words as a see-through picture, so the video's own frames can play
 * under them in the film. Call it after snap() of the same page. `media` is the box the video fills, `words` what sits over it.
 * Get the frames once with: ffmpeg -i banner.mp4 -vf fps=30,scale=WIDTH:-2 stage/hero/p%03d.jpg   (w%03d for the wide one),
 * and play them with image(name, { video: { prefix: 'hero/p', count: 160, fps: 30, t0 } }).
 */
async function snapBanner(p, name, { media, words }) {
  await p.evaluate(() => window.scrollTo(0, 0));
  const r = await p.evaluate(s => { const b = document.querySelector(s).getBoundingClientRect(); return { x: b.x, y: b.y, w: b.width, h: b.height }; }, media);
  const style = await p.addStyleTag({ content: `html, body, ${media} { background: transparent !important } body * { visibility: hidden !important } ${words}, ${words} * { visibility: visible !important } ${media} :is(img, video) { visibility: hidden !important }` });
  await p.screenshot({ path: `${STILLS}/${name}--herotop.png`, omitBackground: true, clip: { x: r.x, y: r.y, width: r.w, height: r.h } });
  await style.evaluate(e => e.remove());
  const f = `${STILLS}/${name}.json`, meta = JSON.parse(fs.readFileSync(f, 'utf8')); meta.hero = r; fs.writeFileSync(f, JSON.stringify(meta));
}
module.exports = { chromium, fs, B, FILM, phone, tablet, laptop, snap, snapBanner, loadPictures };
