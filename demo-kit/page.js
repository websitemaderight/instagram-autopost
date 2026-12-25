// Opens the film page in a browser at the size of the chosen shape and waits until it is ready to draw.
// It holds the whole film, or only the scenes in `only` ("3,4"). `errors` counts the page's own errors.
const { chromium } = require('playwright'); const path = require('path');
exports.openFilm = async (shape = 'wide', only = '') => {
  const [width, height] = shape === 'tall' ? [1080, 1920] : [1920, 1080];
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const page = await (await browser.newContext({ viewport: { width, height } })).newPage(); const film = { browser, page, width, height, errors: 0 };
  page.on('pageerror', e => { film.errors++; console.log('PAGE ERROR', e.message, (e.stack || '').split('\n').slice(1, 3).join(' | ')); });
  page.on('console', m => { if (m.type() === 'error') console.log('console:', m.text().slice(0, 200)); });
  await page.goto('file://' + path.join(__dirname, 'stage/stage.html') + `?shape=${shape}${only ? '&only=' + only : ''}`);
  await page.evaluate(() => window.whenReady());
  return film;
};
