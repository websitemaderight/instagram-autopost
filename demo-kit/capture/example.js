// Films the stills the starter scenes use. Copy it for a new website: one script per scene, in the order of the story.
// node capture/example.js        (FILM_URL=http://127.0.0.1:4321 films a private copy)
const { chromium, B, phone, tablet, laptop, snap } = require('./lib');
const open = async (ctx, url) => { const p = await ctx.newPage(); await p.goto(B + url, { waitUntil: 'load' }); await p.waitForTimeout(1500); return p; };
(async () => {
  const b = await chromium.launch();
  const ph = await phone(b);
  const home = await open(ph, '/');
  const pick = 'a[href="/collections/kundan"]';
  // `fixed` names bars that stay on screen while the page scrolls; `boxes` names parts the film taps, rings or zooms to
  await snap(home, 'home', { full: true, fixed: { head: '.header' }, boxes: { pick } });
  await home.goto(B + '/jewellery/kundan-ruby-choker-set', { waitUntil: 'load' }); await home.waitForTimeout(1200);
  await snap(home, 'item', { full: true, fixed: { head: '.header' }, boxes: { ask: 'main a[href*="/contact?"]' } });
  await snap(await open(await laptop(b), '/'), 'home-L', { full: true, fixed: { head: '.header' } });
  await snap(await open(await tablet(b), '/'), 'home-T');
  await b.close();
})().catch(e => { console.error('ERR', e.message.slice(0, 500)); process.exit(1); });
