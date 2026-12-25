// What every demo film shares: the two shapes, scene timing from the voice, and the shots that come back in each film
// (photo rail, day turning to night, three screens, end card). The scenes of one website go in scenes.js.
'use strict';
const SHAPE = new URLSearchParams(location.search).get('shape') === 'tall' ? 'tall' : 'wide';
const TALL = SHAPE === 'tall';
const L = !TALL ? {
  W: 1920, H: 1080,
  top: 0, phone: { x: 1392, y: 556 }, pk: 1.04, zoom: 1.36, edge: 56, edgeLow: 56, glowAt: '73% 52%',
  cap: { x: 150, y: 300, w: 860, size: 1 },
  lap: { x: 1244, y: 556 }, lk: 0.9, lapCap: { x: 150, y: 300, w: 430, size: 0.66 },
  brand: { x: 150, y: 84, h: 42 },
  day: { x: 156, y: 968, w: 720 },
} : {
  W: 1080, H: 1920,
  // the words sit on top, and the device fills the space under them
  top: 620, phone: { x: 540, y: 1270 }, pk: 1.4, zoom: 1.25, edge: 640, edgeLow: 36, maxS: 1.55, glowAt: '50% 66%',
  cap: { x: 84, y: 262, w: 912, size: 0.78 },
  lap: { x: 540, y: 1100 }, lk: 0.68, lapCap: { x: 84, y: 262, w: 912, size: 0.78 },
  brand: { x: 84, y: 96, h: 44 },
  day: { x: 90, y: 200, w: 900 },
};
STAGE.W = L.W; STAGE.H = L.H; STAGE.top = L.top;
const stage = document.getElementById('stage');
stage.style.width = L.W + 'px'; stage.style.height = L.H + 'px';
stage.style.setProperty('--shop', FILM.colours[0]); stage.style.setProperty('--shop-ink', FILM.colours[1]);
if (FILM.icon) stage.style.setProperty('--icon', `url(${FILM.icon})`);

// ── our own words, in one place. The tagline is Anu's (Dec 25 2026).
const US = {
  tagline: ['Business aapka,', 'website banane ki', 'zimmedaari', '<em>hamari.</em>'],
  what: 'We build websites for small businesses',
  contacts: ['WhatsApp +91 94672 80004', 'websitemaderight.com'],
};
const YOU = 'You', CUSTOMER = FILM.customer;   // whose screen it is; the customer's chip has its own colour

// ── timing: every scene follows the recorded voice (CUES, written by voice/join.py)
/** The rows of a scene, numbered from 1 like the script: rows(3)[2].s is when scene 3, row 2 starts being spoken. */
const rows = n => [null, ...CUES.filter(c => c.scene === n).map(c => ({ s: c.start, e: c.end }))];
const IDS = [...new Set(CUES.map(c => c.scene))];
const firstOf = n => CUES.find(c => c.scene === n).start;
const lastOf = n => Math.max(...CUES.filter(c => c.scene === n).map(c => c.end));
/** A scene starts halfway through the pause before its first line. */
const startOf = n => { const i = IDS.indexOf(n); return i <= 0 ? 0 : (lastOf(IDS[i - 1]) + firstOf(n)) / 2 - 0.15; };
const endOf = n => { const i = IDS.indexOf(n); return i === IDS.length - 1 ? lastOf(n) + 4 : startOf(IDS[i + 1]); };   // the end card holds 4 s
/** One device hands over to the next: the first fades as the second slides in. */
const until = (S, t) => ({ from: S.from - 1, to: t + 0.15 });
const after = (S, t, to = null) => ({ from: t - 0.1, to: to ?? S.to + 2, slide: 90 });

// ── light for each part of the day
const glowBg = (w, h, colour, base) => `radial-gradient(${w}px ${h}px at ${L.glowAt}, ${colour} 0%, transparent 70%), ${base}`;
const BG = {
  day: glowBg(1100, 900, '#EAF2EA', '#F9F8F3'),
  morning: glowBg(1200, 900, '#FFF6E2', 'linear-gradient(180deg, #FBF1DE 0%, #F8F1E4 100%)'),
  noon: glowBg(1100, 900, '#FFF4DC', '#F9F8F3'),
  evening: glowBg(1100, 900, '#F6E7DA', '#F8F4EE'),
  night: glowBg(900, 800, '#16303A', '#0B1A21'),
};

const BUILD = {};   // scene id -> the function that builds it
const defScene = (id, build) => { BUILD[id] = build; };
function scene(n, opts = {}) {
  const S = new Scene(stage, { id: n, from: startOf(n), to: endOf(n), bg: BG.day, cut: n === IDS[0], ...opts });
  SCENES.push(S); return S;
}
/** Where devices go. In the tall shape they sit in their own layer, which fades out under the words at the top. */
const devRoot = S => (TALL ? (S.devs || (S.devs = el('div', 'devs', S.root))) : S.root);
/** A phone, framed close: its top near the top of the picture, its lower end running off the bottom. */
function phone(S, opts = {}) {
  const d = S.add(new Device(devRoot(S), { kind: 'phone', anchor: L.phone, k: L.pk, ...opts }));
  d.close = d.topAt(L.zoom, L.edge); d.low = d.bottomAt(L.zoom, L.edgeLow);
  d.row = (y, fy = 0.5) => d.rowAt(L.zoom, y, fy);
  d.maxS = L.maxS;
  d.camera = [[0, d.close]];
  return d;
}
const laptop = (S, opts = {}) => S.add(new Device(devRoot(S), { kind: 'laptop', anchor: L.lap, k: L.lk, inside: true, ...opts }));
const caption = (S, opts = {}) => S.add(new Caption(S.root, { ...L.cap, ...opts }));
if (TALL) {
  // three stacked lines only fit above the phone at the smaller size
  const say = Caption.prototype.say;
  Caption.prototype.say = function (text, from, to, o = {}) { return say.call(this, text, from, to, o.stack && text.split(' · ').length > 2 ? { ...o, small: true } : o); };
}
const layer = (S, html = '', cls = '') => el('div', `layer ${cls}`, S.root, html);

// ── shots that come back in every film
/** Three photos from the website set out like a rail, complete on the first frame. They leave at `out`. */
function photoRail(S, files, out) {
  const P = !TALL
    ? [{ x: 1092, y: 628, w: 340, r: -4 }, { x: 1712, y: 628, w: 340, r: 4 }, { x: 1402, y: 548, w: 432, r: 0 }]
    : [{ x: 244, y: 1372, w: 420, r: -4 }, { x: 836, y: 1372, w: 420, r: 4 }, { x: 540, y: 1252, w: 600, r: 0 }];
  const rail = layer(S), T0 = S.from;
  const cards = P.map((p, i) => {
    const e = el('div', 'photo', rail, `<img data-src="${files[i]}" alt="">`);
    e.style.cssText = `left:${p.x - p.w / 2}px;top:${p.y - p.w * 0.625}px;width:${p.w}px;height:${p.w * 1.25}px`;
    return { ...p, e, i };
  });
  S.onDraw(t => {
    for (const c of cards) {
      const settle = 1 - ramp(t, T0 - 0.2, 1.6, 'outQuint'), gone = ramp(t, out - 0.5 + (2 - c.i) * 0.04, 0.42, 'in');
      const drift = (t - T0) * (c.r ? 2.2 : 3.4);
      c.e.style.opacity = 1 - gone;
      c.e.style.transform = `translate(0, ${settle * (26 + c.i * 12) - drift + gone * 26}px) rotate(${c.r * (1 - settle * 0.4)}deg) scale(${1 + settle * 0.035 + (t - T0) * 0.004 - gone * 0.06})`;
    }
  });
}
/** The room turns to night from `on` to `off` while the lit phone stays. Captions passed in turn light while it is dark. */
function nightRoom(S, on, off, caps = []) {
  const night = t => ramp(t, on - 0.1, 0.8, 'inOut') * (1 - ramp(t, off, 1.2, 'inOut'));
  const dark = layer(S); dark.style.background = BG.night;
  const { x, y } = L.phone, glow = el('div', 'glow', S.root);
  glow.style.cssText = `left:${x - 620}px;top:${y - 620}px;width:1240px;height:1240px`;
  const INK = [16, 35, 31], LIGHT = [244, 246, 241];
  S.onDraw(t => {
    const n = night(t); dark.style.opacity = n; glow.style.opacity = n * (0.85 + 0.15 * Math.sin(t * 1.3));
    for (const c of caps) c.root.style.setProperty('--ink', `rgb(${INK.map((v, i) => Math.round(v + (LIGHT[i] - v) * n)).join(',')})`);
  });
  NIGHTS.push(night);
  return night;
}
const NIGHTS = [];   // read by the overlay, so our mark turns light in the dark
/** The website on a laptop, a tablet and a phone together. `stills`: { laptop, tablet, phone }. */
function threeScreens(S, stills, from, to, { barBg = '#F9F7F2', barFg = '#16181a', video = null } = {}) {
  const life = { from: from - 0.15, to, fade: 0.45 };
  const D = [
    ['laptop', !TALL ? { x: 1340, y: 490 } : { x: 540, y: 940 }, !TALL ? 0.64 : 0.66],
    ['tablet', !TALL ? { x: 930, y: 660 } : { x: 350, y: 1390 }, !TALL ? 0.37 : 0.5],
    ['phone', !TALL ? { x: 1742, y: 690 } : { x: 800, y: 1440 }, !TALL ? 0.52 : 0.62],
  ];
  D.forEach(([kind, anchor, k], i) => {
    const d = S.add(new Device(devRoot(S), { kind, anchor, k, statusTime: '9:41', barBg, life }));
    d.image(stills[kind], { from: S.from - 1, barBg, barFg, video: video ? { t0: from, ...video[kind] } : null });
    d.pose = [[from - 0.15 + i * 0.12, { y: 46 }], [from + 0.6 + i * 0.12, { y: 0 }, 'outQuint']];
  });
}
const contactHtml = () => US.contacts.map(c => `<span><i></i>${c}</span>`).join('');
/** Our WhatsApp number and website, slid in under the three screens. */
function contactLine(S, from, to) {
  const c = el('div', 'contact', S.root, contactHtml());
  c.style.cssText = TALL ? 'left:40px;top:1764px;width:1000px;justify-content:center' : `left:${L.cap.x}px;top:${L.cap.y + 400}px;width:520px`;
  S.onDraw(t => { c.style.opacity = window01(t, from, to, 0.4); c.style.transform = `translateY(${(1 - ramp(t, from, 0.6, 'outQuint')) * 24}px)`; });
}
/** The end card: logo, tagline as it is spoken, then what we do and how to reach us as our name is said. Holds to the last frame. */
function endCard(S, row) {
  const [a, b, c, d] = US.tagline;
  const card = el('div', `endcard ${SHAPE}`, S.root, `<img data-src="horizontal.svg" alt=""><h2>${a}<br>${b}${TALL ? '<br>' : ' '}${c} ${d}</h2><p>${US.what}</p><div class="contact">${contactHtml()}</div>`);
  const [logo, line, what, reach] = card.children, at = row.s - 0.35;
  S.onDraw(t => {
    const on = ramp(t, at - 0.25, 0.5, 'inOut'); card.style.display = on > 0 ? 'grid' : 'none'; card.style.opacity = on;
    const rise = (e, t0) => { e.style.opacity = ramp(t, t0, 0.45); e.style.transform = `translateY(${(1 - ramp(t, t0, 0.6, 'outQuint')) * 22}px)`; };
    rise(logo, at - 0.1); rise(line, row.s - 0.05); rise(what, row.e - 1.1); rise(reach, row.e - 0.5);
  });
}

// ── always on top: our mark, and a line of progress if film.json has `stops` ([[scene, label], ...])
function overlays() {
  const brand = el('div', 'brand', stage, '<img src="horizontal.svg" alt=""><img src="horizontal-dark.svg" alt="">');
  brand.style.cssText = `left:${L.brand.x}px;top:${L.brand.y}px;height:${L.brand.h}px`;
  const [light, dark] = brand.children, end = startOf(IDS.at(-1));
  const line = el('div', 'dayline', stage);
  line.style.cssText = `left:${L.day.x}px;top:${L.day.y}px;width:${L.day.w}px`;
  const stops = (FILM.stops || []).map(([n, label]) => { const s = el('div', 'stop', line, `<b></b><i></i><span>${label}</span>`); return { s, fill: s.firstChild, at: startOf(n) }; });
  OVERLAYS.push({ draw(t) {
    const leave = 1 - ramp(t, end - 0.3, 0.5);
    const isDark = SCENES.some(s => s.dark && t >= s.from && t < s.to);
    const night = Math.max(isDark ? 1 : 0, 0, ...NIGHTS.map(f => f(t)));
    light.style.opacity = leave * (1 - night); dark.style.opacity = leave * night;
    if (!stops.length) return;
    line.style.opacity = ramp(t, stops[0].at, 0.8) * leave; line.classList.toggle('night', night > 0.5);
    let now = 0; stops.forEach((p, i) => { if (t >= p.at) now = i; });
    stops.forEach((p, i) => {
      p.s.className = `stop${i < now ? ' done' : ''}${i === now ? ' now' : ''}`;
      const next = stops[i + 1];
      p.fill.style.width = (next ? clamp((t - p.at) / (next.at - p.at)) * 100 : 0) + '%';
    });
  } });
}

/** Called once at the end of scenes.js. `?only=3,4` builds just those scenes, which is how one scene is rendered alone. */
function startFilm() {
  window.built = (async () => {
    // the hand-made screens are measured as they are built, so the fonts must be in first
    await Promise.all(['400 16px "DM Sans Variable"', '700 16px "DM Sans Variable"', '400 16px "Instrument Serif"', 'italic 400 16px "Instrument Serif"'].map(f => document.fonts.load(f, 'A₹')));
    const only = new URLSearchParams(location.search).get('only');
    for (const id of IDS) {
      if (only && !only.split(',').includes(String(id))) continue;
      if (!BUILD[id]) throw new Error(`scene ${id} is in the script but has no defScene(${id}, ...) in scenes.js`);
      BUILD[id]();
    }
    overlays();
  })();
}
