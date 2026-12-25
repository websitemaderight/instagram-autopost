// The film, scene by scene. Times come from the approved voice track (cues.js), so pictures follow the voice.
'use strict';
const SHAPE = new URLSearchParams(location.search).get('shape') === 'tall' ? 'tall' : 'wide';
const L = SHAPE === 'wide' ? {
  W: 1920, H: 1080,
  top: 0, phone: { x: 1392, y: 556 }, pk: 1.04, zoom: 1.36, edge: 56, edgeLow: 56, glowAt: '73% 52%',
  cap: { x: 150, y: 300, w: 860, size: 1 },
  lap: { x: 1244, y: 556 }, lk: 0.9, lapCap: { x: 150, y: 300, w: 430, size: 0.66 },
  brand: { x: 150, y: 84, h: 42 },
  day: { x: 156, y: 968, w: 720 },
  chai: { x: 1790, y: 840, r: 150 },
} : {
  W: 1080, H: 1920,
  // the words sit on top, and the device fills the space under them
  top: 620, phone: { x: 540, y: 1270 }, pk: 1.4, zoom: 1.25, edge: 640, edgeLow: 36, maxS: 1.55, glowAt: '50% 66%',
  cap: { x: 84, y: 262, w: 912, size: 0.78 },
  lap: { x: 540, y: 1100 }, lk: 0.68, lapCap: { x: 84, y: 262, w: 912, size: 0.78 },
  brand: { x: 84, y: 96, h: 44 },
  day: { x: 90, y: 200, w: 900 },
  chai: { x: 950, y: 1790, r: 130 },
};
STAGE.W = L.W; STAGE.H = L.H; STAGE.top = L.top;
const stage = document.getElementById('stage');
stage.style.width = L.W + 'px'; stage.style.height = L.H + 'px';

const cue = (scene, row) => { const c = CUES.find(c => c.scene === scene && c.row === row); return { s: c.start, e: c.end }; };
/** The rows of a scene, numbered from 1 like the script: rows(3)[2] is scene 3, row 2. */
const rows = n => [null, ...CUES.filter(c => c.scene === n).map(c => ({ s: c.start, e: c.end }))];
const firstOf = n => CUES.find(c => c.scene === n).start;
const lastOf = n => Math.max(...CUES.filter(c => c.scene === n).map(c => c.end + (c.hold || 0)));   // hold: the picture stays a little after the line
const LAST_SCENE = Math.max(...CUES.map(c => c.scene));
/** A scene starts halfway through the pause before its first line. */
/** A scene number can be missing from the film: scene 2, the store's introduction, moved into the opening. */
const HAS = n => CUES.some(c => c.scene === n);
const prevOf = n => { let p = n - 1; while (p > 0 && !HAS(p)) p--; return p; };
const nextOf = n => { let p = n + 1; while (p < LAST_SCENE && !HAS(p)) p++; return p; };
const startOf = n => (n <= 1 ? 0 : (lastOf(prevOf(n)) + firstOf(n)) / 2 - 0.15);
const endOf = n => (n >= LAST_SCENE ? lastOf(n) + 4 : startOf(nextOf(n)));

const DAY_BG = `radial-gradient(1100px 900px at ${L.glowAt}, #EAF2EA 0%, rgba(234,242,234,0) 68%), #F9F8F3`;
const MORNING_BG = `radial-gradient(1200px 900px at ${L.glowAt}, #FFF6E2 0%, rgba(255,246,226,0) 70%), linear-gradient(180deg, #FBF1DE 0%, #F8F1E4 100%)`;
const NOON_BG = `radial-gradient(1100px 900px at ${L.glowAt}, #FFF4DC 0%, rgba(255,244,220,0) 68%), #F9F8F3`;
const EVENING_BG = `radial-gradient(1100px 900px at ${L.glowAt}, #F6E7DA 0%, rgba(246,231,218,0) 68%), #F8F4EE`;
const NIGHT_BG = `radial-gradient(900px 800px at ${L.glowAt}, #16303A 0%, rgba(22,48,58,0) 70%), #0B1A21`;
const ADMIN_BAR = '#F9F7F2';
const SHOP_BAR = '#1F4B7A';   // the offer strip at the top of the shop
const YOU = 'You', CUSTOMER = 'Your customer';

function scene(n, opts = {}) {
  const S = new Scene(stage, { id: n, from: startOf(n), to: endOf(n), bg: DAY_BG, ...opts });
  SCENES.push(S); return S;
}
/** A phone, framed close: its top near the top of the picture, its lower end running off the bottom. */
/** Where devices go. In the tall shape they sit in their own layer, which fades out under the words at the top. */
const devRoot = S => (SHAPE === 'wide' ? S.root : (S.devs || (S.devs = el('div', 'devs', S.root))));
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
if (SHAPE === 'tall') {
  // three stacked lines only fit above the phone at the smaller size
  const say = Caption.prototype.say;
  Caption.prototype.say = function (text, from, to, o = {}) { return say.call(this, text, from, to, o.stack && text.split(' · ').length > 2 ? { ...o, small: true } : o); };
}
const layer = (S, html, cls = '') => el('div', `layer ${cls}`, S.root, html);
/** One device hands over to the next: the first fades as the second slides in. */
const until = (S, t) => ({ from: S.from - 1, to: t + 0.15 });
const after = (S, t, to = null) => ({ from: t - 0.1, to: to ?? S.to + 2, slide: 90 });
const orderMail = (n, amount, time, fresh = false) => ({ who: 'The Drape Room', time, subject: `New order ORD-${n}, ₹${amount}`, preview: 'Open this order: clothingstore.websitemaderight.com/admin/orders', fresh });

// ───────────────────────── 0 · The opening: who this film is for, before the day starts
const OPEN = window.OPENING || null;
const T0 = OPEN ? -OPEN.intro : 0;   // the film's first frame. "Good morning!" stays at 0.
const TITLE = OPEN ? rows(0).at(-1).s : 0;   // when the last opening line starts: the title arrives
function scene0() {
  const S = new Scene(stage, { id: 0, from: T0, to: 0, bg: DAY_BG, cut: true, hold: 1.0 });
  SCENES.push(S);
  const [, c1, c2, c3, c4, c5, c6, c7] = rows(0);
  // four pictures, one for each line: outfits, a phone, the store itself, and the title where the morning's phone will be
  const swap = c3.s - 0.3, meet = c5.s - 0.25, title = c7.s - 0.4;
  const dawnBg = layer(S, ''); dawnBg.style.background = MORNING_BG;

  // three outfits from the store, set out like a rail
  const P = SHAPE === 'wide'
    ? [{ f: 'saheli-gharara-set-mustard-1', x: 1092, y: 628, w: 340, r: -4 }, { f: 'gulnaz-anarkali-suit-rose-pink-1', x: 1712, y: 628, w: 340, r: 4 }, { f: 'gulmohar-embroidered-lehenga-navy-1', x: 1402, y: 548, w: 432, r: 0 }]
    : [{ f: 'saheli-gharara-set-mustard-1', x: 244, y: 1372, w: 420, r: -4 }, { f: 'gulnaz-anarkali-suit-rose-pink-1', x: 836, y: 1372, w: 420, r: 4 }, { f: 'gulmohar-embroidered-lehenga-navy-1', x: 540, y: 1252, w: 600, r: 0 }];
  const rail = layer(S, '');
  const cards = P.map((p, i) => {
    const e = el('div', 'outfit', rail, `<img data-src="open/${p.f}.webp" alt="">`);
    e.style.cssText = `left:${p.x - p.w / 2}px;top:${p.y - p.w * 0.625}px;width:${p.w}px;height:${p.w * 1.25}px`;
    return { ...p, e, i };
  });
  S.onDraw(t => {
    dawnBg.style.opacity = ramp(t, title, 0.9, 'inOut');   // the page warms to morning as the title arrives
    for (const c of cards) {
      const settle = 1 - ramp(t, T0 - 0.2, 1.6, 'outQuint'), out = ramp(t, swap - 0.5 + (2 - c.i) * 0.04, 0.42, 'in');   // gone before the phone arrives
      const drift = (t - T0) * (c.r ? 2.2 : 3.4);
      c.e.style.opacity = 1 - out;
      c.e.style.transform = `translate(0, ${settle * (26 + c.i * 12) - drift + out * 26}px) rotate(${c.r * (1 - settle * 0.4)}deg) scale(${1 + settle * 0.035 + (t - T0) * 0.004 - out * 0.06})`;   // they sink back as the phone comes in
    }
  });

  const shop = { barBg: SHOP_BAR, barFg: '#fff' };
  const cap = caption(S);
  let meetCap = cap;
  if (SHAPE === 'tall') {
    // one phone all the way: it comes closer to meet the store, then steps back to where the morning's phone sits
    const ph = phone(S, { statusTime: '7:30', wall: 'wall', life: { from: swap, to: S.to + 3, slide: 90 } });
    ph.image('s05-home', { from: T0 - 1, ...shop, video: { prefix: 'hero/p', count: 160, fps: 30, t0: swap }, scroll: [[c6.s + 0.3, 0], [title - 0.2, 470, 'inOut'], [title + 1.3, 0, 'inOut']] });
    ph.camera = [[swap, ph.home], [meet, ph.home], [meet + 1.3, ph.close, 'inOut'], [title, ph.close], [title + 1.3, { ...ph.home, s: 0.94 }, 'inOut']];
  } else {
    const ph = phone(S, { statusTime: '7:30', wall: 'wall', life: { from: swap, to: meet + 0.1, slide: 90 } });   // gone as the laptop comes up
    ph.image('s05-home', { from: T0 - 1, ...shop, video: { prefix: 'hero/p', count: 160, fps: 30, t0: swap } });
    ph.camera = [[swap, ph.home]];
    // the store itself, wide open on a laptop, as scene 2 used to show it
    const lap = laptop(S, { life: { from: meet, to: title + 0.2 } });
    lap.image('s02-home-L', { from: T0 - 1, video: { prefix: 'hero/w', count: 160, fps: 30, t0: meet }, scroll: [[c6.s + 0.3, 0], [title + 0.3, 1300, 'inOut']] });
    lap.pose = [[meet, { y: 30 }], [meet + 1.6, { y: 0 }, 'out']];
    // and one phone again, where the phone of scene 1 sits, so one phone seems to stay
    const ph2 = phone(S, { statusTime: '7:30', wall: 'wall', life: { from: title + 0.05, to: S.to + 3, slide: 90 } });
    ph2.image('s05-home', { from: T0 - 1, ...shop, video: { prefix: 'hero/p', count: 160, fps: 30, t0: title } });
    ph2.camera = [[title, { ...ph2.home, s: 0.94 }]];
    meetCap = caption(S, L.lapCap);   // the laptop is wide, so its words sit in a narrower column
  }

  const two = { stack: true };
  cap.say('Own a boutique or clothing store? · Or sell clothes from home?', T0 - 1, swap + 0.1, { ...two, stagger: [T0 - 1, c2.s - 0.1] });
  cap.say('Imagine your own website · How much easier your work could be', c3.s, meet + 0.05, { ...two, stagger: [c3.s, c4.s] });
  meetCap.say('The Drape Room · A website we built', c5.s, title, { ...two, stagger: [c5.s, c6.s + 1.3] });
  cap.say('A day with your own online store', c7.s - 0.05, -0.08);
  sound(-0.3, 'door');   // a soft shop bell in the quiet before the morning
}

// ───────────────────────── 1 · 7:30 AM: orders came in overnight
function scene1() {
  const S = scene(1, { bg: MORNING_BG, fade: 0.9 });
  const [, c1, c2, c3] = rows(1);
  const sun = layer(S, '<div class="sun"></div>').firstChild;
  const { x, y, r } = L.chai;
  const chai = layer(S, `<svg class="chai" style="left:${x - r * 1.4}px;top:${y - r * 2.4}px;width:${r * 2.8}px;height:${r * 3.8}px" viewBox="-210 -360 420 570">
    <defs><radialGradient id="tea" cx="38%" cy="34%"><stop offset="0" stop-color="#D39A5C"/><stop offset="1" stop-color="#A7652E"/></radialGradient>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
    <filter id="steam" x="-80%" y="-30%" width="260%" height="160%"><feGaussianBlur stdDeviation="7"/></filter></defs>
    <circle cx="16" cy="26" r="150" fill="rgba(110,72,30,.22)" filter="url(#soft)"/>
    <circle r="150" fill="#FFFDF7" stroke="#EADFCB" stroke-width="2"/><circle r="112" fill="#F6EFE1"/>
    <path d="M 78 -52 C 150 -86, 176 -18, 112 22" fill="none" stroke="#FFFFFF" stroke-width="22" stroke-linecap="round"/>
    <path d="M 78 -52 C 150 -86, 176 -18, 112 22" fill="none" stroke="#E6DBC6" stroke-width="2" transform="translate(0 12)"/>
    <circle r="96" fill="#FFFFFF" stroke="#E6DBC6" stroke-width="2.5"/><circle r="82" fill="url(#tea)"/>
    <path d="M -56 -34 C -38 -62, 4 -70, 30 -58" fill="none" stroke="rgba(255,255,255,.4)" stroke-width="7" stroke-linecap="round"/>
    <g id="wisps" filter="url(#steam)" fill="none" stroke="#B89B7A" stroke-width="15" stroke-linecap="round"><path/><path/><path/></g></svg>`).firstChild;
  const wisps = [...S.root.querySelectorAll('#wisps path')];
  const closeAt = c2.s - 0.9;
  S.onDraw(t => {
    sun.style.transform = `translateX(${t * 5}px)`;
    const near = ramp(t, closeAt, 1.3, 'inOut');
    chai.style.transform = `translate(${near * 96}px, ${near * 70}px) scale(${1 + near * 0.16})`;
    wisps.forEach((p, i) => {
      const ph = (t * 0.16 + i / 3) % 1, x0 = (i - 1) * 40, rise = 60 + ph * 190, sway = Math.sin(t * 0.9 + i * 2.1) * 16;
      p.setAttribute('d', `M ${x0} ${-rise + 40} C ${x0 + 28 + sway} ${-rise - 10}, ${x0 - 28 + sway} ${-rise - 60}, ${x0 + sway * 0.6} ${-rise - 112}`);
      p.style.opacity = Math.sin(ph * Math.PI) * 0.36;
    });
  });

  const ph = phone(S, { statusTime: '7:30', wall: 'wall' });
  const unlock = c2.s - 0.55;
  ph.html('lock', M.lock('7:30', 'Friday, 25 December'), { from: 0, clear: true, barBg: 'transparent', barFg: '#fff', lift: unlock });
  const home = ph.html('home', M.home(3), { from: unlock - 0.05, fade: 0.3, clear: true, barBg: 'transparent', barFg: '#fff' });
  const icon = partBox(home, '#m-admin b');
  const tapAt = c2.s + 0.45;
  ph.tap(home, tapAt, icon.x + icon.w / 2, icon.y + icon.h / 2);
  const dash = ph.image('s01-home', { from: tapAt + 0.22, fade: 0.36, pop: { x: icon.x + icon.w / 2, y: icon.y + icon.h / 2 }, barBg: ADMIN_BAR });
  ph.ringBox(dash, tapAt + 0.9, c3.s - 0.25, 'waiting');
  ph.tapBox(dash, c3.s - 0.2, 'open');
  const orders = ph.image('s03-orders', { from: c3.s + 0.05, fade: 0.22, slide: true, barBg: ADMIN_BAR, scroll: [[c3.s, 0], [c3.s + 0.6, 0], [c3.s + 1.7, 300]] });
  ['paid1', 'paid2', 'paid3'].forEach((k, i) => ph.ringBox(orders, c3.s + 0.4 + i * 0.4, c3.s + 2.25, k, { pad: 5 }));
  const mailAt = c3.s + 2.3;
  const inbox = ph.html('inbox', M.inbox([orderMail(1034, '10,400', '6:10 AM', true), orderMail(1033, '18,500', '1:20 AM', true), orderMail(1032, '28,500', 'Yesterday', true),
    orderMail(1031, '11,200', '23 Dec'), orderMail(1030, '36,500', '23 Dec'), orderMail(1029, '8,400', '22 Dec')], '3 unread'), { from: mailAt, fade: 0.3, slide: true, barBg: '#fff' });
  [0, 1, 2].forEach(i => ph.ring(inbox, mailAt + 0.5 + i * 0.34, S.to + 1, partBox(inbox, `[data-row="${i}"]`), { pad: 0, radius: 0, wash: true }));
  ph.camera = [[0, { ...ph.home, s: 0.94 }], [closeAt, ph.home, 'inOut'], [closeAt + 1.3, ph.close, 'inOut']];

  const cap = caption(S);
  cap.say('7:30 AM', c1.s, c2.s - 0.15);
  cap.clock('7:30 AM', c2.s - 0.1);
  cap.who(YOU, c2.s, S.to);
  cap.say('3 new orders overnight', c2.s, c3.s - 0.1);
  cap.say('Already paid · One email for every order', c3.s, S.to, { stack: true, stagger: [c3.s, mailAt], small: true });
}

// ───────────────────────── 2 · Meet the store
function scene2() {
  const S = scene(2, { bg: MORNING_BG });
  const [, c1, c2, c3] = rows(2);
  if (SHAPE === 'tall') {
    // tall shape: the same home page on a phone. It stops before New arrivals, which holds the outfit added later in the day.
    const ph = phone(S, { statusTime: '7:32', wall: 'wall2' });
    ph.image('s05-home', { from: S.from, barBg: SHOP_BAR, barFg: '#fff', video: { prefix: 'hero/p', count: 160, fps: 30, t0: S.from }, scroll: [[c3.s + 0.4, 0], [c3.e + 0.7, 470, 'inOut']] });
    ph.pose = [[S.from, { y: 30 }], [S.from + 1.6, { y: 0 }, 'out']];
    ph.camera = [[S.from, ph.home], [c1.e - 0.4, ph.home], [c2.s + 0.6, ph.close, 'inOut']];
  } else {
    const lap = laptop(S);
    lap.image('s02-home-L', { from: S.from, video: { prefix: 'hero/w', count: 160, fps: 30, t0: S.from }, scroll: [[c3.s + 0.4, 0], [c3.e + 0.7, 2190, 'inOut']] });
    lap.pose = [[S.from, { y: 30 }], [S.from + 1.6, { y: 0 }, 'out']];
  }
  const cap = caption(S, L.lapCap);
  cap.say('The Drape Room', c1.s - 0.25, c2.s - 0.1);
  cap.say('A website we built', c2.s, c3.s - 0.1);
  cap.say('One day with this website', c3.s, S.to);
}

// ───────────────────────── 3 · 10:00 AM: orders out the door
function scene3() {
  const S = scene(3);
  const c = rows(3);
  const own = phone(S, { statusTime: '10:00', life: until(S, c[5].s - 0.2) });
  const DOWN = 150; // the first order sits in the upper half of the screen
  const orders = own.image('s03-orders', { from: S.from, barBg: ADMIN_BAR, scroll: [[S.from, 0], [c[1].s + 0.9, 0], [c[1].s + 2.0, DOWN]] });
  const t2 = c[2].s;
  own.ringBox(orders, c[1].s + 2.1, t2 + 0.3, 'steps1', { pad: 5 });
  own.tapBox(orders, t2 + 0.2, 'confirm');
  const confirmed = own.image('s03-confirmed', { from: t2 + 0.42, fade: 0.2, barBg: ADMIN_BAR, scroll: [[0, DOWN]] });
  own.ringBox(confirmed, t2 + 0.45, t2 + 1.05, 'now', { pad: 4 });
  own.tapBox(confirmed, t2 + 1.0, 'pack');
  const packed = own.image('s03-packed', { from: t2 + 1.22, fade: 0.2, barBg: ADMIN_BAR, scroll: [[0, DOWN]] });
  own.ringBox(packed, t2 + 1.25, t2 + 1.8, 'now', { pad: 4 });
  own.ringBox(packed, t2 + 1.85, c[3].s - 0.35, 'ship', { pad: 5 });
  own.tapBox(packed, c[3].s - 0.25, 'slip');
  const slip = own.image('s03-slip', { from: c[3].s - 0.02, fade: 0.24, slide: true, barBg: '#fff' });
  own.ringBox(slip, c[3].s + 0.35, c[4].s - 0.2, 'to', { pad: 2, radius: 4 });
  const t4 = c[4].s;
  const packed2 = own.image('s03-packed', { from: t4 - 0.12, fade: 0.2, barBg: ADMIN_BAR, scroll: [[0, DOWN]] });
  own.tapBox(packed2, t4 + 0.12, 'ship');
  const sheet = own.image('s03-ship-empty', { from: t4 + 0.34, fade: 0.24, barBg: '#A9A7A3', rise: true });
  own.ringBox(sheet, t4 + 0.6, t4 + 1.3, 'courier', { pad: 3, radius: 4 });
  const filled = own.image('s03-ship-filled', { from: t4 + 1.35, fade: 0.2, barBg: '#A9A7A3' });
  own.ringBox(filled, t4 + 1.4, t4 + 2.3, 'tracking', { pad: 3, radius: 4 });
  own.tapBox(filled, t4 + 2.35, 'send');
  const afterShip = own.image('s03-after-ship', { from: t4 + 2.58, fade: 0.22, barBg: ADMIN_BAR });
  own.tapBox(afterShip, t4 + 2.9, 'shippedTab');
  const shipped = own.image('s03-shipped-tab', { from: t4 + 3.1, fade: 0.22, barBg: ADMIN_BAR });
  own.ringBox(shipped, t4 + 3.2, c[5].s, 'r1', { pad: 2, radius: 6 });
  const onSheet = own.row(575, 0.56);
  own.camera = [[S.from, own.close], [t4 + 0.25, own.close], [t4 + 0.8, onSheet, 'inOut'], [t4 + 2.5, onSheet], [t4 + 3.0, own.close, 'inOut']];

  const t5 = c[5].s;
  const cus = phone(S, { statusTime: '10:06', wall: 'wall2', life: after(S, t5 - 0.15) });
  const note = cus.html('clock', M.lock('10:06', 'Friday, 25 December', [{ who: 'The Drape Room', time: 'now', subject: 'Your The Drape Room order is on its way', preview: 'Hello Sana Ansari, Your order ORD-1034 has left the boutique. It is with Blue Dart, tracking number 77304 58213.' }]),
    { from: t5 - 0.2, clear: true, barBg: 'transparent', barFg: '#fff' });
  const card = partBox(note, '[data-note="0"]');
  sound(t5 + 0.1, 'chime');
  cus.ring(note, t5 + 0.35, t5 + 1.3, card, { pad: 4, radius: 24 });
  cus.tap(note, t5 + 1.3, card.x + card.w * 0.6, card.y + card.h / 2);
  const mail = cus.html('shipmail', M.email({
    subject: 'Your The Drape Room order is on its way', who: 'The Drape Room', to: 'me', time: '10:06 AM',
    lines: ['Hello Sana Ansari,', 'Your order ORD-1034 has left the boutique.',
      'It is with Blue Dart, tracking number 77304 58213. Follow it here: [[https://www.bluedart.com/trackdartresultthirdparty?trackFor=0&trackNo=7730458213]]',
      'See your order: [[https://clothingstore.websitemaderight.com/order/…]]', 'The Drape Room, Jaipur'],
  }), { from: t5 + 1.55, fade: 0.26, slide: true, barBg: '#fff' });
  const link = partBox(mail, '[data-link]');
  cus.ring(mail, t5 + 2.5, S.to + 2, link, { pad: 6, radius: 8 });
  cus.camera = [[t5, cus.close], [c[6].s - 0.2, cus.close], [c[6].s + 1.5, cus.look(mail, link, 1.6, 0, { dy: -30 }), 'inOut']];

  const cap = caption(S);
  cap.clock('10:00 AM', S.from + 0.3);
  cap.who(YOU, S.from + 0.3, t5 - 0.2).who(CUSTOMER, t5 - 0.1, S.to);
  cap.say('Time to ship', c[1].s, c[2].s - 0.1);
  cap.say('Confirm · Pack · Ship', c[2].s, c[3].s - 0.1, { stagger: [t2 + 0.1, t2 + 0.95, t2 + 1.75] });
  cap.say('Packing slip', c[3].s, c[4].s - 0.05);
  cap.say('Tracking number', c[4].s, c[5].s - 0.1);
  cap.say('Shipping email, sent by itself', c[5].s, c[6].s - 0.1, { small: true });
  cap.say('No more “Where is my parcel?”', c[6].s, S.to, { small: true });
}

// ───────────────────────── 4 · 12:30 PM: new stock arrives
function scene4() {
  const S = scene(4, { bg: NOON_BG });
  const c = rows(4);
  const t5 = c[5].s, shopAt = t5 + 2.35;
  const own = phone(S, { statusTime: '12:30', life: until(S, shopAt - 0.1) });
  const list = own.image('s04-products', { from: S.from, barBg: ADMIN_BAR });
  const tAdd = c[1].e - 1.25;
  own.ringBox(list, tAdd - 1.4, tAdd, 'add', { pad: 5, radius: 6 });
  own.tapBox(list, tAdd, 'add');
  own.image('s04-new-empty', { from: tAdd + 0.24, fade: 0.24, slide: true, barBg: ADMIN_BAR });
  const t2 = c[2].s;
  const toDrop = 2281 - 300;
  const form = own.image('s04-new-details', { from: t2 + 0.1, fade: 0.3, barBg: ADMIN_BAR, scroll: [[t2, 110], [t2 + 0.55, 110], [t2 + 1.15, 480], [t2 + 1.45, 480], [t2 + 2.3, toDrop]] });
  own.ringBox(form, t2 + 0.15, t2 + 0.75, 'name', { pad: 3, radius: 4 });
  own.ringBox(form, t2 + 0.8, t2 + 1.5, 'price', { pad: 3, radius: 4 });
  own.tapBox(form, t2 + 2.4, 'drop');
  const t3 = c[3].s, onPhotos = 2423 - 250;
  const photos = own.image('s04-photos', { from: t2 + 2.65, fade: 0.3, barBg: ADMIN_BAR, scroll: [[t2 + 2.65, toDrop], [t3, toDrop], [t3 + 0.7, onPhotos]] });
  own.ringBox(photos, t3 + 0.5, c[4].s - 0.3, 'previews', { pad: 7, radius: 6 });
  const t4 = c[4].s, onStock = 2597 - 300;
  const stock = own.image('s04-stock', { from: t4 - 0.15, fade: 0.3, barBg: ADMIN_BAR, scroll: [[t4 - 0.15, onPhotos], [t4 + 0.6, onStock]] });
  const sb = box('s04-stock', 'stock'), sl = box('s04-stock', 'stockLast');
  own.ring(stock, t4 + 0.5, t5 - 0.3, { x: sb.x, y: sb.y, w: sl.x + sl.w - sb.x, h: sl.y + sl.h - sb.y }, { pad: 7, radius: 6 });
  // saved; now "Show in shop" is ticked and saved again
  const open = own.image('s04-where-open', { from: t5 - 0.2, fade: 0.26, barBg: ADMIN_BAR, scroll: [[0, 458]] });
  own.tapBox(open, t5 + 0.5, 'show', { fx: 0.08 });
  const ticked = own.image('s04-show-ticked', { from: t5 + 0.66, fade: 0.14, barBg: ADMIN_BAR, scroll: [[0, 458]] });
  own.ring(ticked, t5 + 0.7, t5 + 1.35, { x: 30, y: 962, w: 330, h: 44 }, { pad: 2, radius: 6 });
  own.tapPart(ticked, t5 + 1.3, 'bar', { fx: 0.8 });
  const shown = own.image('s04-shown', { from: t5 + 1.5, fade: 0.24, barBg: ADMIN_BAR });
  own.ringBox(shown, t5 + 1.65, shopAt + 0.2, 'note', { pad: 0, radius: 4 });
  const closer = own.look(photos, 'previews', 1.62, t3 + 0.7, { dy: 40 });
  own.camera = [[S.from, own.close], [t3 + 0.3, own.close], [t3 + 1.2, closer, 'inOut'], [t4 - 0.4, closer], [t4 + 0.4, own.close, 'inOut'], [t5 - 0.5, own.close], [t5 + 0.1, own.low, 'inOut'], [t5 + 1.35, own.low], [t5 + 1.85, own.close, 'inOut']];

  const cus = phone(S, { statusTime: '12:41', wall: 'wall2', life: after(S, shopAt) });
  const arrivals = cus.image('s04-new-arrivals', { from: shopAt - 0.2, barBg: SHOP_BAR, barFg: '#fff', scroll: [[shopAt, 0], [shopAt + 0.3, 0], [shopAt + 1.0, 190]] });
  cus.ringBox(arrivals, shopAt + 1.0, c[6].s - 0.1, 'first', { pad: 4, radius: 4 });
  const t6 = c[6].s;
  const page = cus.image('s06-product', { from: t6 + 0.1, fade: 0.3, slide: true, barBg: SHOP_BAR, barFg: '#fff', scroll: [[t6, 0], [t6 + 0.5, 0], [t6 + 1.3, 960]] });
  const s1 = box('s06-product', 'sizeS'), s2 = box('s06-product', 'sizeM');
  cus.ring(page, t6 + 1.5, S.to + 1, { x: s1.x, y: s1.y, w: s2.x + s2.w - s1.x, h: s1.h }, { pad: 5, radius: 4 });
  cus.camera = [[shopAt, cus.close], [t6 + 1.2, cus.close], [t6 + 2.3, cus.look(page, 'sizes', 1.62, t6 + 1.3, { dy: 20 }), 'inOut']];

  const cap = caption(S);
  cap.clock('12:30 PM', S.from + 0.3);
  cap.who(YOU, S.from + 0.3, shopAt - 0.15).who(CUSTOMER, shopAt - 0.05, S.to);
  cap.say('New stock', c[1].s, c[2].s - 0.1);
  cap.say('Name · Price · Photos', c[2].s, c[3].s - 0.1, { stagger: [t2, t2 + 0.75, t2 + 1.45] });
  cap.say('Photos fitted for you', c[3].s, c[4].s - 0.1);
  cap.say('Stock for every colour and size', c[4].s, c[5].s - 0.1, { small: true });
  cap.say('Live in your store', c[5].s, c[6].s - 0.1);
  cap.say('Sold-out sizes switch off by themselves', c[6].s, S.to, { small: true });
}

// ───────────────────────── 5 · 1:30 PM: meanwhile, a customer is browsing
function scene5() {
  const S = scene(5, { bg: NOON_BG });
  const c = rows(5);
  const swap = c[1].s + 2.2;
  // lunch: the owner's phone rests by the plate
  const plate = layer(S, `<svg class="plate" style="left:${SHAPE === 'tall' ? 690 : L.W - 360}px;top:${SHAPE === 'tall' ? 1010 : L.H / 2 - 230}px;width:640px;height:640px" viewBox="-350 -350 700 700">
    <defs><filter id="pshadow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
    <radialGradient id="steel" cx="38%" cy="32%"><stop offset="0" stop-color="#FAFAF8"/><stop offset=".7" stop-color="#E3E5E4"/><stop offset="1" stop-color="#CFD3D2"/></radialGradient>
    <radialGradient id="dal" cx="40%" cy="35%"><stop offset="0" stop-color="#F2C14E"/><stop offset="1" stop-color="#D99A26"/></radialGradient>
    <radialGradient id="sabzi" cx="40%" cy="35%"><stop offset="0" stop-color="#8DB36B"/><stop offset="1" stop-color="#5E8A45"/></radialGradient>
    <radialGradient id="roti" cx="42%" cy="38%"><stop offset="0" stop-color="#F0D6A6"/><stop offset="1" stop-color="#DDB877"/></radialGradient></defs>
    <circle cx="20" cy="30" r="300" fill="rgba(90,70,40,.22)" filter="url(#pshadow)"/>
    <circle r="300" fill="url(#steel)" stroke="#C3C8C7" stroke-width="3"/><circle r="262" fill="none" stroke="#D5D9D8" stroke-width="3"/>
    <g transform="translate(-118 -132)"><circle r="84" fill="#DCDFDE" stroke="#C3C8C7" stroke-width="3"/><circle r="70" fill="url(#dal)"/><circle cx="-18" cy="-14" r="6" fill="#B5471B"/><circle cx="22" cy="12" r="5" fill="#5E8A45"/><circle cx="6" cy="-28" r="4" fill="#5E8A45"/></g>
    <g transform="translate(72 -166)"><circle r="76" fill="#DCDFDE" stroke="#C3C8C7" stroke-width="3"/><circle r="63" fill="url(#sabzi)"/><circle cx="-16" cy="8" r="9" fill="#F3EBD3"/><circle cx="18" cy="-12" r="8" fill="#F3EBD3"/><circle cx="10" cy="22" r="7" fill="#F3EBD3"/></g>
    <g transform="translate(-40 92)"><circle r="128" fill="url(#roti)" stroke="#CDA869" stroke-width="2"/><circle cx="-36" cy="-30" r="10" fill="#C99B5A" opacity=".55"/><circle cx="40" cy="26" r="13" fill="#C99B5A" opacity=".5"/><circle cx="-8" cy="52" r="8" fill="#C99B5A" opacity=".5"/><circle cx="52" cy="-44" r="7" fill="#C99B5A" opacity=".5"/>
      <path d="M -128 0 A 128 128 0 0 1 60 -113 L -20 30 Z" fill="#E8CB96" stroke="#CDA869" stroke-width="2"/></g>
    <g transform="translate(176 40)"><ellipse rx="70" ry="92" fill="#FDFCF8"/><ellipse rx="56" ry="76" fill="#F6F2E7"/></g></svg>`).firstChild;
  const own = phone(S, { statusTime: '1:30', wall: 'wall', life: { from: S.from - 1, to: swap + 0.2, fade: 0.5 } });
  own.html('lock', M.lock('1:30', 'Friday, 25 December'), { from: S.from - 1, clear: true, barBg: 'transparent', barFg: '#fff' });
  own.camera = [[S.from, { ...own.home, s: 0.8 }], [swap, { ...own.home, s: 0.84 }, 'linear']];
  own.pose = [[S.from, { x: -140, y: 10, rot: -7 }]];
  S.onDraw(t => { const a = 1 - ramp(t, swap - 0.1, 0.5, 'in'); plate.style.opacity = a; plate.style.transform = `translate(${(1 - a) * 80}px, 0)`; });

  const cus = phone(S, { statusTime: '1:32', wall: 'wall2', life: after(S, swap) });
  const top = { barBg: SHOP_BAR, barFg: '#fff' };
  const GREEN = 4433;
  const t2 = c[2].s, t3 = c[3].s, t4 = c[4].s, t5 = c[5].s, t6 = c[6].s, t7 = c[7].s;
  const home = cus.image('s05-home', { from: swap - 0.2, ...top, video: { prefix: 'hero/p', count: 160, fps: 30, t0: swap },
    scroll: [[swap, 0], [t2 - 0.25, 0], [t2 + 0.5, 800, 'inOut'], [t3 - 0.25, 800], [t3 + 0.35, 1590, 'inOut'], [t4 - 0.2, 1590], [t4 + 0.6, GREEN, 'inOut']] });
  cus.ringBox(home, t2 + 0.6, t3 - 0.2, 'weddings', { pad: 4, radius: 4 });
  const p1 = box('s05-home', 'price1'), p3 = box('s05-home', 'price3');
  cus.ring(home, t3 + 0.4, t4 - 0.15, { x: p1.x, y: p1.y, w: p1.w, h: p3.y + p3.h - p1.y }, { pad: 6, radius: 6 });
  cus.tapBox(home, t4 + 0.95, 'green');
  const green = cus.image('s05-home-green', { from: t4 + 1.15, fade: 0.22, ...top, video: { prefix: 'hero/p', count: 160, fps: 30, t0: swap }, scroll: [[t4, GREEN], [t5 + 0.1, GREEN], [t5 + 1.9, 0, 'inOut']] });
  cus.ringBox(green, t4 + 1.3, t5, 'picks', { pad: 6, radius: 8 });
  // the search, slow enough to read each step: the word typed wrong, the suggestion, then the result
  cus.tap(green, t6 + 0.15, 274, 146);
  const find = cus.image('s05-search-empty', { from: t6 + 0.38, fade: 0.22, slide: true, ...top });
  cus.ringBox(find, t6 + 0.5, t6 + 0.95, 'q', { pad: 3, radius: 4 });
  const typed = cus.image('s05-search-typed', { from: t6 + 0.9, fade: 0.2, ...top });
  cus.ringBox(typed, t6 + 0.95, t6 + 2.0, 'q', { pad: 3, radius: 4 });
  cus.tapBox(typed, t6 + 2.1, 'go');
  const nothing = cus.image('s05-search-nothing', { from: t6 + 2.3, fade: 0.22, ...top });
  const pick = t7 + 1.1;   // the suggestion is tapped as the voice says the search suggests the word itself
  cus.ringBox(nothing, t6 + 2.65, pick + 0.1, 'did', { pad: 6, radius: 6 });
  cus.tapBox(nothing, pick, 'did', { fx: 0.6 });
  cus.image('s05-search-velvet', { from: pick + 0.2, fade: 0.24, ...top, scroll: [[pick + 0.3, 0], [pick + 1.1, 0], [S.to, 240]] });
  const onDid = cus.look(nothing, 'did', 1.6, 0, { dx: -90, dy: -75 });   // the search box above the middle, the suggestion below it
  // closer from the moment the word is typed, so the wrong spelling and the suggestion under it are both easy to read
  cus.camera = [[t6 + 0.5, cus.close], [t6 + 0.9, cus.close], [t6 + 1.6, onDid, 'inOut'], [pick + 0.15, onDid], [pick + 1.0, cus.close, 'inOut']];

  const cap = caption(S);
  cap.clock('1:30 PM', S.from + 0.3);
  cap.who(YOU, S.from + 0.3, swap - 0.1).who(CUSTOMER, swap, S.to);
  cap.say('Your website is at work', c[1].s, t2 - 0.1);
  cap.say('Shop by occasion', t2, t3 - 0.1);
  cap.say('Shop by budget', t3, t4 - 0.1);
  cap.say('Shop by colour', t4, t5 - 0.1);
  cap.say('All on the home page', t5, t6 - 0.1);
  cap.say('Search that forgives spelling', t6, S.to, { small: true });
}

// ───────────────────────── 6 · The outfit, up close
function scene6() {
  const S = scene(6, { bg: NOON_BG });
  const c = rows(6);
  const cus = phone(S, { statusTime: '1:36', wall: 'wall2' });
  const top = { barBg: SHOP_BAR, barFg: '#fff' };
  const t1 = c[1].s, t2 = c[2].s, t3 = c[3].s, SIZES = 960;
  const page = cus.image('s06-product', { from: S.from, ...top, scroll: [[S.from, 0], [S.from + 0.3, 0], [t1 + 0.3, 150, 'inOut']] });
  cus.tapBox(page, t1 + 0.75, 'photo', { fy: 0.55 });
  cus.image('s06-viewer', { from: t1 + 0.98, fade: 0.26, barBg: '#F3EEE8', zoom: [[t1 + 1.5, { s: 1, x: 195, y: 422 }], [t2 - 0.5, { s: 2.3, x: 205, y: 520 }, 'inOut']] });
  const back = cus.image('s06-product', { from: t2 - 0.12, fade: 0.26, ...top, scroll: [[t2 - 0.1, 150], [t2 + 0.9, SIZES, 'inOut']] });
  cus.ringBox(back, t2 + 1.0, t2 + 2.9, 'sizes', { pad: 6, radius: 6 });
  const pickAt = t2 + 3.25;
  cus.tapBox(back, pickAt, 'custom');
  const custom = cus.image('s06-custom', { from: pickAt + 0.2, fade: 0.16, ...top, scroll: [[0, SIZES]] });
  cus.ringBox(custom, pickAt + 0.35, S.to + 1, 'custom', { pad: 5, radius: 6 });
  const onPick = cus.look(custom, 'custom', 1.62, 0, { dy: -40 });
  cus.camera = [[S.from, cus.close], [t3 - 0.2, cus.close], [t3 + 0.9, onPick, 'inOut']];

  const cap = caption(S);
  cap.who(CUSTOMER, S.from + 0.3, S.to);
  cap.clock('1:30 PM', S.from - 2);
  cap.say('Zoom in for a closer look', t1, t2 - 0.1, { small: true });
  cap.say('Custom stitched', t2, t3 - 0.1);
  cap.say('Stitching charge added by itself', t3, S.to, { small: true });
}

// ───────────────────────── 7 · The order
function scene7() {
  const S = scene(7, { bg: NOON_BG });
  const c = rows(7);
  const [t1, t2, t3, t4, t5, t6] = [1, 2, 3, 4, 5, 6].map(i => c[i].s);
  const cus = phone(S, { statusTime: '1:38', wall: 'wall2', life: until(S, t6 - 0.25) });
  const top = { barBg: SHOP_BAR, barFg: '#fff' };
  const page = cus.image('s06-custom', { from: S.from, ...top, scroll: [[0, 960]] });
  const addAt = t1 + 1.75;
  cus.tapBox(page, addAt, 'add');
  const drawer = cus.image('s07-drawer', { from: addAt + 0.2, fade: 0.26, rise: true, barBg: '#F3EEE8' });
  const pr = box('s07-drawer', 'price');
  cus.ring(drawer, addAt + 0.7, t2 - 0.35, { x: pr.x, y: pr.y - 2, w: 196, h: 60 }, { pad: 7, radius: 6 });
  cus.tapBox(drawer, t2 - 0.3, 'view');
  const BAG = 330;
  const bag = cus.image('s07-bag', { from: t2 - 0.08, fade: 0.24, slide: true, ...top, scroll: [[t2, 0], [t2 + 0.15, 0], [t2 + 0.8, BAG, 'inOut']] });
  cus.ringBox(bag, t2 + 0.85, t3 + 0.6, 'totals', { pad: 6, radius: 6 });
  cus.tapBox(bag, t3 + 0.75, 'codeInput', { fx: 0.3 });
  const typed = cus.image('s07-bag-code-typed', { from: t3 + 1.25, fade: 0.2, ...top, scroll: [[0, BAG]] });
  cus.ringBox(typed, t3 + 1.3, t3 + 2.0, 'codeInput', { pad: 3, radius: 4 });
  cus.tapBox(typed, t3 + 2.0, 'apply');
  const coded = cus.image('s07-bag-code', { from: t3 + 2.25, fade: 0.24, ...top, scroll: [[0, BAG]] });
  cus.ringBox(coded, t3 + 2.6, t4 - 0.3, 'note', { pad: 6, radius: 6 });
  cus.tapBox(coded, t4 - 0.2, 'checkout');
  const out = cus.image('s07-checkout-empty', { from: t4 + 0.05, fade: 0.24, slide: true, barBg: '#F3EEE8', scroll: [[t4, 0], [t4 + 0.4, 0], [t4 + 1.3, 190, 'inOut']] });
  const PAY = 1480 - 420;
  const filledIn = cus.image('s07-checkout-filled', { from: t5 + 0.15, fade: 0.5, barBg: '#F3EEE8', scroll: [[t5, 190], [t5 + 0.7, 190], [t5 + 1.7, PAY, 'inOut']] });
  cus.tapBox(filledIn, t5 + 2.0, 'pay');
  const paid = cus.image('s07-paid', { from: t5 + 2.25, fade: 0.26, barBg: SHOP_BAR, barFg: '#fff' });
  cus.ringBox(paid, t5 + 2.6, t6, 'h1', { pad: 8, radius: 6 });
  const onNote = cus.look(coded, 'note', 1.62, 0, { dy: -60 });
  cus.camera = [[S.from, cus.close], [t3 + 2.4, cus.close], [t3 + 3.4, onNote, 'inOut'], [t4 - 0.6, onNote], [t4 + 0.1, cus.close, 'inOut']];

  const own = phone(S, { statusTime: '1:41', wall: 'wall', life: after(S, t6 - 0.2) });
  const noteAt = t6 + 0.45, openAt = t6 + 1.45, alertAt = openAt + 0.45;
  const lock = own.html('lock', M.lock('1:41', 'Friday, 25 December', [{ who: 'The Drape Room', time: 'now', subject: 'New order ORD-1035, ₹16,020', preview: 'Open this order: clothingstore.websitemaderight.com/admin/orders' }]), { from: t6 - 0.3, clear: true, barBg: 'transparent', barFg: '#fff' });
  const card = lock.wrap.querySelector('[data-note]'), cb = partBox(lock, '[data-note]');
  S.onDraw(t => { const a = ramp(t, noteAt, 0.45, 'outQuint'); card.style.opacity = ramp(t, noteAt, 0.25); card.style.transform = `translateY(${(1 - a) * -46}px) scale(${0.96 + 0.04 * a})`; });
  sound(noteAt, 'order');
  own.tap(lock, openAt - 0.2, cb.x + cb.w * 0.6, cb.y + cb.h / 2);
  const dash = own.image('s07-alert', { from: openAt, fade: 0.3, pop: { x: cb.x + cb.w / 2, y: cb.y + cb.h / 2 }, barBg: ADMIN_BAR });
  own.ringBox(dash, alertAt, S.to + 1, 'alert', { pad: 5, radius: 10 });
  own.camera = [[t6, own.close], [alertAt + 0.1, own.close], [alertAt + 1.1, own.look(dash, 'alert', 1.56, 0, { dy: 190 }), 'inOut']];

  const cap = caption(S);
  cap.clock('1:30 PM', S.from - 2);
  cap.who(CUSTOMER, S.from - 1, t6 - 0.3).who(YOU, t6 - 0.2, S.to);
  cap.say('One tap to the bag', t1, t2 - 0.1);
  cap.say('Offers apply by themselves', t2, t3 - 0.1, { small: true });
  cap.say('The best offer wins', t3, t4 - 0.1);
  cap.say('No account needed', t4, t5 - 0.1);
  cap.say('Address · Pay online · Done', t5, t6 - 0.1, { stagger: [t5, t5 + 1.5, t5 + 2.3], stack: true });
  cap.say('New order!', t6, S.to);
}

// ───────────────────────── 8 · 3:00 PM: a customer has a question
function scene8() {
  const S = scene(8);
  const c = rows(8);
  const [t1, t2, t3] = [c[1].s, c[2].s, c[3].s];
  const ask = 'Hi, I have a question about <mark>Mehr velvet suit set</mark> in <mark>Maroon</mark>: <a>https://clothingstore.websitemaderight.com/products/mehr-velvet-suit-set?colour=Maroon</a>';
  const cus = phone(S, { statusTime: '3:00', wall: 'wall2', life: until(S, t3 - 0.25) });
  const page = cus.image('s08-product', { from: S.from, barBg: SHOP_BAR, barFg: '#fff', scroll: [[S.from, 0], [t1, 0], [t1 + 1.2, 130, 'inOut']] });
  cus.ringPart(page, t1 + 1.0, t2 + 0.4, 'chat', { pad: 7, radius: 40 });
  const tapAt = t2 + 0.45;
  cus.tapPart(page, tapAt, 'chat');
  const draft = cus.html('ask', M.chat({ name: 'The Drape Room', sub: 'Boutique', initial: 'D', draft: ask }), { from: tapAt + 0.22, fade: 0.26, slide: true, barBg: '#0B6B57', barFg: '#fff' });
  const marks = [...draft.wrap.querySelectorAll('mark')];
  const sendAt = t3 - 1.0;
  const sb = partBox(draft, '.send');
  cus.tap(draft, sendAt, sb.x + sb.w / 2, sb.y + sb.h / 2);
  sound(sendAt + 0.2, 'sent'); sound(t3 + 0.25, 'chime');
  cus.html('asked', M.chat({ name: 'The Drape Room', sub: 'Boutique', initial: 'D', bubbles: [{ me: true, html: ask, time: '3:01 PM' }] }), { from: sendAt + 0.2, fade: 0.2, barBg: '#0B6B57', barFg: '#fff' });
  S.onDraw(t => marks.forEach((m, i) => { m.style.background = `rgba(0,107,84,${0.2 * ramp(t, t2 + 2.2 + i * 1.0, 0.3)})`; }));
  cus.camera = [[S.from, cus.close], [t1 + 0.2, cus.close], [t1 + 1.3, cus.low, 'inOut'], [tapAt, cus.low], [tapAt + 0.7, cus.close, 'inOut'], [t2 + 1.7, cus.close], [t2 + 2.6, cus.look(draft, partBox(draft, '.draft'), 1.7, 0, { dx: 20, dy: -60 }), 'inOut']];

  const own = phone(S, { statusTime: '3:01', wall: 'wall', life: after(S, t3 - 0.2) });
  const reply = 'Hello! Happy to help. What would you like to know?';
  const got = own.html('got', M.chat({ name: 'Ritu Malhotra', sub: 'Customer', initial: 'R', bubbles: [{ me: false, html: ask, time: '3:01 PM' }], draft: ' ' }), { from: t3 - 0.3, barBg: '#0B6B57', barFg: '#fff' });
  const box0 = got.wrap.querySelector('.draft'), bub = got.wrap.querySelector('.bub');
  S.onDraw(t => {
    const n = Math.floor(clamp((t - (t3 + 1.5)) / 1.5) * reply.length);
    box0.textContent = reply.slice(0, n); box0.classList.toggle('hint', n === 0);
    const a = ramp(t, t3 + 0.25, 0.35); bub.style.opacity = a; bub.style.transform = `translateY(${(1 - a) * 14}px)`;
  });

  own.camera = [[t3 - 0.3, own.close], [t3 + 0.5, own.close], [t3 + 1.5, own.look(got, partBox(got, '.bub'), 1.6, 0, { dy: 30 }), 'inOut']];

  const cap = caption(S);
  cap.clock('3:00 PM', S.from + 0.3);
  cap.who(CUSTOMER, S.from + 0.3, t3 - 0.3).who(YOU, t3 - 0.2, S.to);
  cap.say('A customer has a question', t1, t2 - 0.1, { small: true });
  cap.say('Outfit and colour, already typed', t2, t3 - 0.1, { small: true });
  cap.say('You know which outfit', t3, S.to);
}

// ───────────────────────── 9 · 5:00 PM: a festival offer
function scene9() {
  const S = scene(9, { bg: EVENING_BG });
  const c = rows(9);
  const [t1, t2, t3, t4, t5, t6] = [1, 2, 3, 4, 5, 6].map(i => c[i].s);
  const own = phone(S, { statusTime: '5:00', life: until(S, t4 - 0.25) });
  const list = own.image('s09-offers', { from: S.from, barBg: ADMIN_BAR, scroll: [[S.from, 0], [t1 + 0.6, 0], [t1 + 1.6, 150, 'inOut']] });
  const addAt = c[1].e - 1.0;
  own.ringBox(list, addAt - 1.2, addAt, 'add', { pad: 5, radius: 6 });
  own.tapBox(list, addAt, 'add');
  own.image('s09-new-empty', { from: addAt + 0.22, fade: 0.24, slide: true, barBg: ADMIN_BAR });
  const q2 = t2 + 1.25, q3 = t2 + 2.35;
  const how = own.image('s09-new-q12', { from: t2 + 0.1, fade: 0.3, barBg: ADMIN_BAR, scroll: [[t2, 0], [t2 + 0.1, 0], [t2 + 0.7, 330, 'inOut']] });
  own.ringBox(how, t2 + 0.6, q2, 'value', { pad: 4, radius: 4 });
  const which = own.image('s09-new-items', { from: q2, fade: 0.3, barBg: ADMIN_BAR, scroll: [[q2, 1110]] });
  ['sharara', 'lehengas', 'silk'].forEach((k, i) => own.ringBox(which, q2 + 0.3 + i * 0.2, q3, k, { pad: 2, radius: 4 }));
  const filled = own.image('s09-new-filled', { from: q3, fade: 0.3, barBg: ADMIN_BAR, scroll: [[q3, 1830], [t3 - 0.2, 1830], [t3 + 0.6, 2220, 'inOut']] });
  own.ringBox(filled, q3 + 0.3, t3 - 0.1, 'starts', { pad: 3, radius: 4 });
  own.ringBox(filled, q3 + 0.5, t3 - 0.1, 'ends', { pad: 3, radius: 4 });
  own.ringBox(filled, t3 + 0.7, c[3].e - 0.5, 'preview', { pad: 5, radius: 6 });
  const saveAt = c[3].e - 0.45;
  own.tapBox(filled, saveAt, 'save');
  const saved = own.image('s09-offers-after', { from: saveAt + 0.22, fade: 0.24, barBg: ADMIN_BAR, scroll: [[0, 150]] });
  own.ringBox(saved, saveAt + 0.5, t4, 'festive', { pad: 2, radius: 6 });

  const shop = phone(S, { statusTime: '5:02', wall: 'wall2', life: { ...after(S, t4 - 0.2), to: t5 - 0.1 } });
  const strip = shop.image('s09-home', { from: t4 - 0.3, barBg: SHOP_BAR, barFg: '#fff' });
  shop.camera = [[t4, shop.close], [t4 + 0.5, shop.close], [t4 + 1.5, shop.look(strip, 'bar1', 1.7, 0, { dy: 190 }), 'inOut']];

  const own2 = phone(S, { statusTime: '5:03', life: { ...after(S, t5 - 0.15), to: t6 - 0.1 } });
  const codes = own2.image('s09-offers-after', { from: t5 - 0.3, barBg: ADMIN_BAR, scroll: [[0, 938]] });
  own2.ringBox(codes, t5 + 0.2, t5 + 1.1, 'code', { pad: 2, radius: 6 });
  own2.tapBox(codes, t5 + 1.1, 'emailLink');
  const mail = own2.image('s09-email', { from: t5 + 1.32, fade: 0.24, slide: true, barBg: ADMIN_BAR });
  own2.ringBox(mail, t5 + 1.7, t5 + 2.7, 'all', { pad: 3, radius: 6 });
  own2.tapBox(mail, t5 + 2.7, 'chosen', { fx: 0.1 });
  const chosen = own2.image('s09-email-chosen', { from: t5 + 2.9, fade: 0.22, barBg: ADMIN_BAR, scroll: [[t5 + 2.9, 0], [t5 + 3.1, 0], [t5 + 3.8, 250, 'inOut']] });
  own2.ringBox(chosen, t5 + 3.2, t6, 'chosen', { pad: 3, radius: 6 });
  ['p1', 'p3', 'p4'].forEach((k, i) => own2.ringBox(chosen, t5 + 3.6 + i * 0.2, t6, k, { pad: 0, radius: 0, wash: true }));

  const cus = phone(S, { statusTime: '5:10', wall: 'wall3', life: after(S, t6 - 0.15) });
  const lock = cus.html('lock', M.lock('5:10', 'Friday, 25 December', [{ who: 'The Drape Room', time: 'now', subject: '10% off your order', preview: 'Hi Meera, Here is an offer from The Drape Room, just for you.' }]), { from: t6 - 0.3, clear: true, barBg: 'transparent', barFg: '#fff' });
  const card = partBox(lock, '[data-note="0"]');
  sound(t6 + 0.1, 'chime');
  cus.tap(lock, t6 + 0.9, card.x + card.w * 0.6, card.y + card.h / 2);
  const offer = cus.html('offer', M.email({ subject: '10% off your order', who: 'The Drape Room', to: 'me', time: '5:10 PM',
    lines: ['Hi Meera,', 'Here is an offer from The Drape Room, just for you.', '<strong>10% off your order. Not on sale items.</strong>', 'Use the code ((GET10)) in your bag or at checkout.', '{{Shop now}}', '~You get this email because you asked The Drape Room for offers. <u>Unsubscribe</u>'] }), { from: t6 + 1.12, fade: 0.26, slide: true, barBg: '#fff' });
  cus.ring(offer, t6 + 1.7, t6 + 3.3, partBox(offer, '[data-code]'), { pad: 6, radius: 4 });
  const btn = partBox(offer, '.btn');
  cus.tap(offer, t6 + 3.4, btn.x + btn.w / 2, btn.y + btn.h / 2);
  cus.image('s09-shop', { from: t6 + 3.62, fade: 0.26, slide: true, barBg: SHOP_BAR, barFg: '#fff', scroll: [[t6 + 3.6, 0], [t6 + 3.9, 0], [S.to + 0.5, 260]] });

  const cap = caption(S);
  cap.clock('5:00 PM', S.from + 0.3);
  cap.who(YOU, S.from + 0.3, t4 - 0.3).who('Your store', t4 - 0.2, t5 - 0.2).who(YOU, t5 - 0.1, t6 - 0.2).who(CUSTOMER, t6 - 0.1, S.to);
  cap.say('A festival offer', t1, t2 - 0.1);
  cap.say('How much · Which collections · Which dates', t2, t3 - 0.1, { stack: true, stagger: [t2 + 0.1, q2, q3], small: true });
  cap.say('Three simple questions', t3, t4 - 0.1);
  cap.say('Live at the top of your store', t4, t5 - 0.1, { small: true });
  cap.say('Email a discount code', t5, t6 - 0.1, { small: true, sub: 'To everyone, or a chosen few.' });
  cap.say('A reason to come back', t6, S.to);
}

// ───────────────────────── 10 · 8:00 PM: a review comes in
function scene10() {
  const S = scene(10, { bg: EVENING_BG });
  const c = rows(10);
  const [t1, t2, t3] = [c[1].s, c[2].s, c[3].s];
  const own = phone(S, { statusTime: '8:00', life: until(S, t2 - 0.25) });
  const dash = own.image('s10-home', { from: S.from, barBg: ADMIN_BAR, scroll: [[S.from, 0], [t1 - 0.2, 0], [t1 + 0.5, 230, 'inOut']] });
  const tile = { x: 16, y: 690, w: 358, h: 44 }; // the Reviews line under "Your shop": 1 waiting for you
  own.ring(dash, t1 + 0.5, t1 + 1.15, tile, { pad: 4, radius: 8 });
  own.tapBox(dash, t1 + 1.1, tile);
  const waiting = own.image('s10-waiting', { from: t1 + 1.32, fade: 0.24, slide: true, barBg: ADMIN_BAR });
  own.tapBox(waiting, t1 + 2.0, 'open', { fx: 0.5, fy: 0.3 });
  const review = own.image('s10-review', { from: t1 + 2.22, fade: 0.24, slide: true, barBg: ADMIN_BAR, scroll: [[t1 + 2.2, 0], [t1 + 2.6, 0], [t2 - 0.3, 120, 'inOut']] });
  own.ringBox(review, t1 + 2.5, t2, 'stars', { pad: 6, radius: 6 });

  const cus = phone(S, { statusTime: '4:12', wall: 'wall3', life: { ...after(S, t2 - 0.2), to: t3 - 0.1 } });
  const ask = cus.html('ask', M.email({ subject: 'How do you like your Noori sharara set?', who: 'The Drape Room', to: 'me', time: '4:10 PM',
    lines: ['Hello Pooja Agarwal,', 'We hope you love your Noori sharara set. Would you tell other shoppers how it was? It takes a minute, and you can add photos of you wearing it.',
      'Write a review: [[https://clothingstore.websitemaderight.com/order/…/review]]', 'We read every review before it shows on our website. This is the only email we will send you about it.', 'The Drape Room, Jaipur'] }), { from: t2 - 0.3, barBg: '#fff' });
  const link = partBox(ask, '[data-link]');
  cus.ring(ask, t2 + 0.9, t2 + 2.0, link, { pad: 5, radius: 6 });
  cus.tap(ask, t2 + 2.0, link.x + link.w * 0.4, link.y + link.h / 2);
  const empty = cus.image('s10-form-empty', { from: t2 + 2.22, fade: 0.24, slide: true, barBg: SHOP_BAR, barFg: '#fff', scroll: [[t2 + 2.2, 0], [t2 + 2.5, 0], [t2 + 3.1, 400, 'inOut']] });
  cus.tapBox(empty, t2 + 3.2, 'stars', { fx: 0.42 });
  const filled = cus.image('s10-form-filled', { from: t2 + 3.4, fade: 0.3, barBg: SHOP_BAR, barFg: '#fff', scroll: [[t2 + 3.4, 400], [t2 + 3.9, 400], [t2 + 4.8, 920, 'inOut']] });
  cus.ringBox(filled, t2 + 3.5, t2 + 4.0, 'stars', { pad: 6, radius: 6 });
  cus.tapBox(filled, t2 + 5.0, 'send');
  cus.image('s10-form-sent', { from: t2 + 5.22, fade: 0.26, barBg: SHOP_BAR, barFg: '#fff', scroll: [[0, 60]] });

  const homeAt = t3 + 2.85;
  const own2 = phone(S, { statusTime: '8:01', life: { ...after(S, t3 - 0.15), to: homeAt - 0.1 } });
  const again = own2.image('s10-review', { from: t3 - 0.3, barBg: ADMIN_BAR, scroll: [[0, 290]] });
  own2.tapBox(again, t3 + 0.55, 'approve');
  const approved = own2.image('s10-approved', { from: t3 + 0.78, fade: 0.24, barBg: ADMIN_BAR });
  own2.ringBox(approved, t3 + 0.9, t3 + 1.5, 'note', { pad: 0, radius: 4 });
  const published = own2.image('s10-published', { from: t3 + 1.5, fade: 0.24, barBg: ADMIN_BAR, scroll: [[0, 150]] });
  own2.ringBox(published, t3 + 1.6, t3 + 2.15, 'sw', { pad: 6, radius: 20 });
  own2.tapBox(published, t3 + 2.1, 'sw');
  const onHome = own2.image('s10-on-home', { from: t3 + 2.3, fade: 0.16, barBg: ADMIN_BAR, scroll: [[0, 150]] });
  own2.ringBox(onHome, t3 + 2.35, homeAt, 'sw', { pad: 6, radius: 20 });

  const shop = phone(S, { statusTime: '8:02', wall: 'wall2', life: after(S, homeAt) });
  const loved = shop.image('s10-home-reviews', { from: homeAt - 0.2, barBg: SHOP_BAR, barFg: '#fff' });
  shop.ringBox(loved, homeAt + 0.5, S.to + 1, 'first', { pad: 4, radius: 6 });

  const cap = caption(S);
  cap.clock('8:00 PM', S.from + 0.3);
  cap.who(YOU, S.from + 0.3, t2 - 0.3).who(CUSTOMER, t2 - 0.2, t3 - 0.2).who(YOU, t3 - 0.1, homeAt - 0.15).who('Your store', homeAt - 0.05, S.to);
  cap.say('A new review', t1, t2 - 0.1);
  cap.say('Asked for by the website', t2, t3 - 0.1, { small: true, sub: '7 days after shipping' });
  cap.say('You approve · You choose the home page', t3, S.to, { stack: true, stagger: [t3, t3 + 1.6], small: true });
}

// ───────────────────────── 11 · 10:00 PM: the day's numbers
function scene11() {
  const S = scene(11, { bg: EVENING_BG });
  const c = rows(11);
  const [t1, t2, t3, t4, t5, t6] = [1, 2, 3, 4, 5, 6].map(i => c[i].s);
  const words = [t3 + 1.0, t3 + 1.75, t3 + 2.5, t3 + 3.15];
  if (SHAPE === 'tall') {
    // tall shape: the same reports on the owner's phone
    const own = phone(S, { statusTime: '10:00' });
    const bar = { barBg: ADMIN_BAR };
    const dash = own.image('s11-home', { from: S.from, ...bar });
    own.ringBox(dash, t1 + 2.3, t2 - 0.35, 'sales', { pad: 5, radius: 8 });
    own.tapBox(dash, t2 - 0.3, 'reports');
    const TOP = 1510 - 96, MID = 2592 - 96, SIZES = 3348 - 96, COLOURS = 3760 - 330;
    const sales = own.image('s11-sales', { from: t2 - 0.08, fade: 0.24, slide: true, ...bar, scroll: [[t2, 0], [t2 + 0.5, 0], [t3 - 0.1, 250, 'inOut'], [t3 + 0.1, 250], [words[0], TOP, 'inOut'], [words[1] - 0.25, TOP], [words[1] + 0.4, MID, 'inOut'], [words[2] - 0.3, MID], [words[2] + 0.3, SIZES, 'inOut'], [words[3] - 0.25, SIZES], [words[3] + 0.3, COLOURS, 'inOut']] });
    own.ringBox(sales, words[0] + 0.1, words[1] + 0.1, 'topRow', { pad: 3, radius: 6, wash: true });
    own.ringBox(sales, words[1] + 0.45, words[2] + 0.1, 'collectionsRow', { pad: 3, radius: 6, wash: true });
    own.ringBox(sales, words[2] + 0.35, words[3] + 0.1, 'sizesRow', { pad: 3, radius: 6, wash: true });
    own.ringBox(sales, words[3] + 0.35, t4 - 0.2, 'coloursRow', { pad: 3, radius: 6, wash: true });
    own.image('s11-customers', { from: t4 - 0.1, fade: 0.3, ...bar, scroll: [[t4, 0], [t4 + 0.3, 0], [t4 + 1.2, 869 - 96, 'inOut']] });
    const offers = own.image('s11-offers', { from: t5 - 0.1, fade: 0.3, ...bar, scroll: [[t5, 0], [t5 + 0.2, 0], [t5 + 0.9, 430, 'inOut']] });
    own.ringBox(offers, t5 + 1.0, t6 - 0.2, 'each', { pad: 6, radius: 8 });
    own.image('s11-sales', { from: t6 - 0.05, fade: 0.35, ...bar, scroll: [[t6, 0], [S.to, 160, 'linear']] });
    own.camera = [[S.from, own.home], [t1 + 1.4, own.home], [t1 + 2.4, own.close, 'inOut']];
  } else {
    const lap = laptop(S, { address: 'clothingstore.websitemaderight.com/admin' });
    const dash = lap.image('s11-home-L', { from: S.from });
    lap.ringBox(dash, t1 + 2.3, t2 - 0.2, 'sales', { pad: 5, radius: 8 });
    const TOP = 1183 - 150, MID = 2165 - 170, LOW = 2623 - 170;
    const sales = lap.image('s11-sales-L', { from: t2 - 0.05, fade: 0.3, scroll: [[t2, 0], [t2 + 0.5, 0], [t3 - 0.1, 240, 'inOut'], [t3 + 0.1, 240], [words[0], TOP, 'inOut'], [words[1] - 0.25, TOP], [words[1] + 0.4, MID, 'inOut'], [words[2] - 0.3, MID], [words[2] + 0.3, LOW, 'inOut']] });
    lap.ringBox(sales, words[0] + 0.1, words[1] + 0.1, 'topRow', { pad: 3, radius: 6, wash: true });
    lap.ringBox(sales, words[1] + 0.45, words[2] + 0.1, 'collectionsRow', { pad: 3, radius: 6, wash: true });
    lap.ringBox(sales, words[2] + 0.35, t4 - 0.2, 'sizesRow', { pad: 3, radius: 6, wash: true });
    lap.ringBox(sales, words[3], t4 - 0.2, 'coloursRow', { pad: 3, radius: 6, wash: true });
    const customers = lap.image('s11-customers-L', { from: t4 - 0.1, fade: 0.3, scroll: [[t4, 0], [t4 + 0.3, 0], [t4 + 1.2, 330, 'inOut']] });
    const offers = lap.image('s11-offers-L', { from: t5 - 0.1, fade: 0.3 });
    lap.ringBox(offers, t5 + 0.5, t6 - 0.2, 'each', { pad: 6, radius: 8 });
    const whole = lap.image('s11-sales-L', { from: t6 - 0.05, fade: 0.35, scroll: [[t6, 0], [S.to, 160, 'linear']] });
    const at = (screen, key, s, t, o) => lap.look(screen, key, s, t, o);
    const onSales = at(dash, 'sales', 2.3, 0, { dx: -70, dy: 20 });
    lap.camera = [[S.from, lap.home], [t1 + 1.6, lap.home], [t1 + 2.6, onSales, 'inOut'], [t2 - 0.4, onSales], [t2 - 0.05, lap.home, 'inOut'],
      [t2 + 0.3, lap.home], [t3 - 0.2, { s: 1.3, cx: 800, cy: 400 }, 'inOut'], [t3 + 0.2, { s: 1.3, cx: 800, cy: 400 }],
      [words[0], at(sales, 'topRow', 1.34, words[0], { dy: 190 }), 'inOut'], [words[1] - 0.25, at(sales, 'topRow', 1.34, words[0], { dy: 190 })],
      [words[1] + 0.4, at(sales, 'collections', 1.7, words[1] + 0.4, { dy: 60 }), 'inOut'], [words[2] - 0.3, at(sales, 'collections', 1.7, words[1] + 0.4, { dy: 60 })],
      [words[2] + 0.3, at(sales, 'sizes', 1.7, words[2] + 0.3, { dy: 60 }), 'inOut'], [words[3] - 0.25, at(sales, 'sizes', 1.7, words[2] + 0.3, { dy: 60 })],
      [words[3] + 0.3, at(sales, 'colours', 1.7, words[2] + 0.3, { dy: 60 }), 'inOut'], [t4 - 0.4, at(sales, 'colours', 1.7, words[2] + 0.3, { dy: 60 })],
      [t4 - 0.05, lap.home, 'inOut'], [t4 + 0.4, lap.home], [t4 + 1.3, at(customers, 'best', 1.5, t4 + 1.2, { dy: -40 }), 'inOut'], [t5 - 0.45, at(customers, 'best', 1.5, t4 + 1.2, { dy: -40 })],
      [t5 - 0.1, lap.home, 'inOut'], [t5 + 0.2, lap.home], [t5 + 0.9, at(offers, 'each', 1.22, 0, { dy: -40 }), 'inOut'], [t6 - 0.45, at(offers, 'each', 1.22, 0, { dy: -40 })], [t6 - 0.05, lap.home, 'inOut']];
  }
  const cap = caption(S, L.lapCap);
  cap.clock('10:00 PM', S.from + 0.3);
  cap.who(YOU, S.from + 0.3, S.to);
  cap.say('Today’s sales, against last week', t1, t2 - 0.1, { small: true });
  cap.say('Reports', t2, t3 - 0.1);
  cap.say('What sells most', t3, t4 - 0.1, { list: ['Product', 'Collection', 'Size', 'Colour'], stagger: [t3, ...words] });
  cap.say('Your top customers', t4, t5 - 0.1);
  cap.say('What each offer brought in', t5, t6 - 0.1, { small: true });
  cap.say('Reports are for the owner only', t6, S.to, { small: true });
}

// ───────────────────────── 12 · 11:00 PM: closed, and still open
function scene12() {
  const S = scene(12, { bg: NIGHT_BG, dark: true, fade: 0.9 });
  const c = rows(12);
  const [t1, t2, t3, t4] = [1, 2, 3, 4].map(i => c[i].s);
  const offAt = t1 + 0.9;
  const shade = layer(S, '<div class="night-shade"></div>').firstChild;
  const own = phone(S, { statusTime: '11:00', wall: 'wall', dark: true, life: { from: S.from - 1, to: t2 - 0.1, fade: 0.7 } });
  own.html('lock', M.lock('11:00', 'Friday, 25 December'), { from: S.from - 1, clear: true, barBg: 'transparent', barFg: '#fff' });
  own.camera = [[S.from, { ...own.home, s: 0.8 }]];
  own.pose = [[S.from, { rot: -6, y: 10 }]];
  own.off = [[offAt, 0], [offAt + 0.5, 1, 'inOut']];
  sound(offAt, 'off');
  const { x, y } = L.phone;
  const glow = el('div', 'glow', S.root); glow.style.cssText = `left:${x - 620}px;top:${y - 620}px;width:1240px;height:1240px`;
  const cus = phone(S, { statusTime: '11:04', wall: 'wall3', dark: true, life: { from: t2 - 0.35, to: S.to + 2, fade: 0.9 } });
  const top = { barBg: SHOP_BAR, barFg: '#fff' };
  const list = cus.image('s12-new-arrivals', { from: t2 - 0.4, ...top, scroll: [[t2 - 0.3, 120], [t3 - 0.15, 760, 'inOut']] });
  cus.tapBox(list, t3 - 0.2, 't3');
  const page = cus.image('s12-product', { from: t3, fade: 0.22, slide: true, ...top, scroll: [[0, 790]] });
  cus.tapBox(page, t3 + 0.4, 'c2');
  const picked = cus.image('s12-product-colour', { from: t3 + 0.6, fade: 0.18, ...top, scroll: [[0, 790]] });
  cus.ringBox(picked, t3 + 0.65, t3 + 1.3, 'c2', { pad: 4, radius: 4 });
  cus.tapBox(picked, t3 + 1.35, 'add');
  const drawer = cus.image('s12-drawer', { from: t3 + 1.55, fade: 0.22, rise: true, barBg: '#F3EEE8' });
  cus.tapBox(drawer, t3 + 2.05, 'checkout');
  cus.image('s12-checkout', { from: t3 + 2.25, fade: 0.24, slide: true, barBg: '#F3EEE8' });
  const far = { ...cus.home, s: 0.84 };
  cus.camera = [[t2 - 0.4, far], [t3 - 0.8, far], [t3 + 0.1, cus.close, 'inOut'], [t4 - 0.3, cus.close], [t4 + 1.3, far, 'inOut']];
  S.onDraw(t => {
    shade.style.opacity = 0.62 * ramp(t, offAt, 0.9, 'inOut') * (1 - 0.45 * ramp(t, t2 - 0.3, 0.9));
    glow.style.opacity = ramp(t, t2 - 0.2, 1.0) * (0.85 + 0.15 * Math.sin(t * 1.3));
  });

  const cap = caption(S, { dark: true });
  cap.clock('11:00 PM', t2 - 0.2);
  cap.who(YOU, t2 - 0.2, t2 - 0.19).who(CUSTOMER, t2 - 0.1, S.to);
  cap.say('11:00 PM', t1 - 0.3, t2 - 0.25);
  cap.say('Someone is still browsing', t2, t3 - 0.1, { small: true });
  cap.say('Choosing · Ordering', t3, t4 - 0.1, { stagger: [t3 + 0.3, t3 + 1.3] });
  cap.say('Your store is closed. · Your website is open.', t4, S.to, { stack: true, small: true, stagger: [t4, t4 + 1.2] });
}

// ───────────────────────── 13 · Your store
function scene13() {
  const S = scene(13, { bg: '#F9F8F3', fade: 0.6 });
  const c = rows(13);
  const [t1, t2, t3, t5] = [1, 2, 3, 5].map(i => c[i].s);
  const t4 = t5 - 0.35, said = c[5].e;   // the end card arrives with the tagline; our name is said last
  // the day again, in three small screens
  const minis = [['7:30 AM', 's03-orders', 150, ADMIN_BAR, '#16181a'], ['12:30 PM', 's04-new-arrivals', 190, SHOP_BAR, '#fff'], ['10:00 PM', 's11-sales', 250, ADMIN_BAR, '#16181a']];
  minis.forEach(([label, still, scroll, barBg, barFg], i) => {
    const at = t1 + 0.1 + i * 0.55, px = (SHAPE === 'tall' ? 195 + i * 345 : 1084 + i * 328), py = (SHAPE === 'tall' ? 1130 : 590) + (i === 1 ? -36 : 0), mk = SHAPE === 'tall' ? 0.8 : 0.74;
    const d = S.add(new Device(devRoot(S), { kind: 'phone', anchor: { x: px, y: py }, k: mk, statusTime: label.replace(/ .M/, ''), life: { from: at, to: t2 - 0.05, fade: 0.35 } }));
    d.image(still, { from: S.from - 1, barBg, barFg, scroll: [[0, scroll]] });
    d.pose = [[at, { y: 40 }], [at + 0.6, { y: 0 }, 'outQuint']];
    const chip = el('div', 'mini-chip', S.root); chip.textContent = label; chip.style.cssText = `left:${px}px;top:${py - 412 * mk / 0.74}px`;
    S.onDraw(t => { chip.style.opacity = window01(t, at + 0.15, t2 - 0.05, 0.3); });
  });
  // the same website with your name, your logo and your products
  const nameAt = t2 + 2.3, logoAt = t2 + 3.5, goodsAt = t2 + 4.7;
  if (SHAPE === 'tall') {
    const own = phone(S, { statusTime: '9:41', wall: 'wall2', life: { from: t2 - 0.2, to: t3 - 0.05, fade: 0.45 } });
    const bar = { barBg: '#F1EBE6' };
    own.image('s13-yours-0', { from: S.from - 1, ...bar });
    own.image('s13-yours-1', { from: nameAt, fade: 0.5, ...bar });
    own.image('s13-yours-2', { from: logoAt, fade: 0.5, ...bar });
    own.image('s13-yours-3', { from: goodsAt, fade: 0.6, ...bar });
    own.camera = [[t2 - 0.2, own.home], [t2 + 1.2, own.home], [nameAt - 0.1, own.close, 'inOut']];
  } else {
    const lap = laptop(S, { life: { from: t2 - 0.2, to: t3 - 0.05, fade: 0.45 } });
    const y0 = lap.image('s13-yours-0-L', { from: S.from - 1 });
    lap.image('s13-yours-1-L', { from: nameAt, fade: 0.5 });
    lap.image('s13-yours-2-L', { from: logoAt, fade: 0.5 });
    lap.image('s13-yours-3-L', { from: goodsAt, fade: 0.6 });
    const onName = lap.look(y0, 'wordmark', 2.2, 0, { dx: 200, dy: 110 });
    lap.camera = [[t2 - 0.2, lap.home], [t2 + 1.2, lap.home], [nameAt - 0.1, onName, 'inOut'], [goodsAt - 0.7, onName], [goodsAt + 0.3, { s: 1.25, cx: 620, cy: 330 }, 'inOut'], [t3, { s: 1.2, cx: 640, cy: 330 }, 'linear']];
  }
  // one store on every screen, and how to reach us
  const trio = { from: t3 - 0.15, to: t4 - 0.05, fade: 0.45 };
  const video = (prefix) => ({ prefix, count: 160, fps: 30, t0: t3 });
  const big = S.add(new Device(devRoot(S), { kind: 'laptop', anchor: SHAPE === 'tall' ? { x: 540, y: 940 } : { x: 1340, y: 490 }, k: SHAPE === 'tall' ? 0.66 : 0.64, life: trio }));
  big.image('s13-home-L', { from: S.from - 1, video: video('hero/w') });
  const tab = S.add(new Device(devRoot(S), { kind: 'tablet', anchor: SHAPE === 'tall' ? { x: 350, y: 1390 } : { x: 930, y: 660 }, k: SHAPE === 'tall' ? 0.5 : 0.37, statusTime: '9:41', barBg: SHOP_BAR, life: trio }));
  tab.image('s13-home-T', { from: S.from - 1, video: video('hero/w'), barBg: SHOP_BAR, barFg: '#fff' });
  const hand = S.add(new Device(devRoot(S), { kind: 'phone', anchor: SHAPE === 'tall' ? { x: 800, y: 1440 } : { x: 1742, y: 690 }, k: SHAPE === 'tall' ? 0.62 : 0.52, statusTime: '9:41', life: trio }));
  hand.image('s13-home-P', { from: S.from - 1, video: video('hero/p'), barBg: SHOP_BAR, barFg: '#fff' });
  [big, tab, hand].forEach((d, i) => { d.pose = [[t3 - 0.15 + i * 0.12, { y: 46 }], [t3 + 0.6 + i * 0.12, { y: 0 }, 'outQuint']]; });
  const contact = el('div', 'contact', S.root, '<span><i></i>WhatsApp +91 94672 80004</span><span><i></i>websitemaderight.com</span>');
  contact.style.cssText = SHAPE === 'tall' ? `left:40px;top:1764px;width:1000px;justify-content:center` : `left:${L.cap.x}px;top:${L.cap.y + 400}px;width:520px`;
  // the end card
  const card = el('div', 'endcard ' + SHAPE, S.root, `<img data-src="horizontal.svg" alt=""><h2>Business aapka,<br>website banane ki${SHAPE === 'tall' ? '<br>' : ' '}zimmedaari <em>hamari.</em></h2><p>We build websites for small businesses</p><div class="contact"><span><i></i>WhatsApp +91 94672 80004</span><span><i></i>websitemaderight.com</span></div>`);
  const [logo, line, free, reach] = card.children;
  S.onDraw(t => {
    const a = window01(t, t3 + 0.9, t4 - 0.05, 0.4); contact.style.opacity = a; contact.style.transform = `translateY(${(1 - ramp(t, t3 + 0.9, 0.6, 'outQuint')) * 24}px)`;
    const on = ramp(t, t4 - 0.25, 0.5, 'inOut'); card.style.display = on > 0 ? 'grid' : 'none'; card.style.opacity = on;
    const rise = (e, at, d = 22) => { const p = ramp(t, at, 0.6, 'outQuint'); e.style.opacity = ramp(t, at, 0.45); e.style.transform = `translateY(${(1 - p) * d}px)`; };
    rise(logo, t4 - 0.1); rise(line, t5 - 0.05); rise(free, said - 1.1); rise(reach, said - 0.5);
  });

  const cap = caption(S);
  cap.say('One day. · One website.', t1 - 0.2, t2 - 0.1, { stack: true, stagger: [t1 - 0.2, t1 + 1.1] });
  const yours = caption(S, L.lapCap);
  yours.say('Your name. · Your logo. · Your products.', t2, t3 - 0.1, { stack: true, small: SHAPE === 'tall', stagger: [nameAt - 0.2, logoAt - 0.2, goodsAt - 0.2] });
  yours.say('Free preview of your website', t3, t4 - 0.15);
}

// ───────────────────────── always on top: our mark, and the line of the day
const DAY_STOPS = [[1, '7:30 AM'], [3, '10 AM'], [4, '12:30 PM'], [5, '1:30 PM'], [8, '3 PM'], [9, '5 PM'], [10, '8 PM'], [11, '10 PM'], [12, '11 PM']];
function overlays() {
  const brand = el('div', 'brand', stage, '<img src="horizontal.svg" alt=""><img src="horizontal-dark.svg" alt="">');
  brand.style.cssText = `left:${L.brand.x}px;top:${L.brand.y}px;height:${L.brand.h}px`;
  const [light, dark] = brand.children;
  const line = el('div', 'dayline', stage);
  line.style.cssText = `left:${L.day.x}px;top:${L.day.y}px;width:${L.day.w}px`;
  const stops = DAY_STOPS.map(([n, label]) => { const s = el('div', 'stop', line, `<b></b><i></i><span>${label}</span>`); return { n, s, fill: s.firstChild, at: startOf(n) }; });
  const end = startOf(13);
  OVERLAYS.push({ draw(t) {
    const leave = 1 - ramp(t, end - 0.3, 0.5);
    const night = ramp(t, startOf(12) + 0.2, 0.9) * leave;
    line.style.opacity = ramp(t, OPEN ? TITLE + 0.35 : 0.6, 0.8) * leave; line.classList.toggle('night', night > 0.5);
    const on = (OPEN ? 1 : ramp(t, 0.3, 0.8)) * leave; light.style.opacity = on * (1 - night); dark.style.opacity = on * night;
    let now = 0; stops.forEach((p, i) => { if (t >= p.at) now = i; });
    stops.forEach((p, i) => {
      p.s.className = `stop${i < now ? ' done' : ''}${i === now ? ' now' : ''}`;
      const next = stops[i + 1];
      p.fill.style.width = (next ? clamp((t - p.at) / (next.at - p.at)) * 100 : 0) + '%';
    });
  } });
}

window.built = (async () => {
  // the hand-made screens are measured as they are built, so the fonts must be in first
  await Promise.all([document.fonts.load('400 16px "DM Sans Variable"', 'A₹'), document.fonts.load('700 16px "DM Sans Variable"', 'A₹'), document.fonts.load('400 16px "Instrument Serif"', 'A'), document.fonts.load('italic 400 16px "Instrument Serif"', 'A')]);
  const q = new URLSearchParams(location.search), one = q.get('scene');
  const only = one != null ? [one, String(prevOf(+one))] : q.get('only') ? q.get('only').split(',') : null;
  [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13].forEach((build, i) => { if ((i ? HAS(i) : OPEN) && (!only || only.includes(String(i)))) build(); });
  overlays();
})();
