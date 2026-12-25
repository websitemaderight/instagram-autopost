// Deterministic compositor for a website demo film. window.setT(t) draws the frame at t seconds.
// Nothing here reads a clock: the same t always gives the same picture, so frames can be stepped and re-rendered.
'use strict';
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const EASE = {
  linear: x => x,
  out: x => 1 - Math.pow(1 - x, 3),
  outQuint: x => 1 - Math.pow(1 - x, 5),
  in: x => x * x * x,
  inOut: x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
};
const mix = (a, b, x) => {
  if (typeof a === 'number') return a + (b - a) * x;
  const o = {};
  for (const k in a) o[k] = a[k] + ((b[k] ?? a[k]) - a[k]) * x;
  return o;
};
/** Keyframes [[t, value, ease?], ...] in time order. The ease names how to arrive at that frame. */
function kf(t, frames) {
  if (!frames || !frames.length) return 0;
  if (t <= frames[0][0]) return frames[0][1];
  for (let i = 1; i < frames.length; i++) {
    const [t1, v1, e] = frames[i];
    const [t0, v0] = frames[i - 1];
    if (t <= t1) return mix(v0, v1, EASE[e || 'inOut'](clamp((t - t0) / (t1 - t0 || 1e-6))));
  }
  return frames[frames.length - 1][1];
}
/** 0 before a, 1 after a + d. */
const ramp = (t, a, d, e = 'out') => EASE[e](clamp((t - a) / d));
/** Fades in from `from` over d, and out before `to`. */
const window01 = (t, from, to, d = 0.3) => Math.min(ramp(t, from, d), 1 - ramp(t, to - d, d, 'in'));
const el = (tag, cls, parent, html) => {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (html != null) e.innerHTML = html;
  if (parent) parent.appendChild(e);
  return e;
};

window.SOUNDS = []; // { t, kind } for the sound track: tap, slide, chime, order, off
const sound = (t, kind) => window.SOUNDS.push({ t: +t.toFixed(3), kind });
const STAGE = { W: 1920, H: 1080, top: 0 }; // top: where the space for devices starts (below the words, in the tall shape) Set by film.js for the shape being drawn
const STILLS = window.STILL_META; // name -> where its parts sit (written by the capture scripts)
/** Where a named part sits on a still, in the still's own pixels (a still cut from the middle of a page starts at its `offset`). */
const box = (still, key) => {
  const m = STILLS[still], b = m?.boxes?.[key];
  if (!b) throw new Error(`no box ${key} on ${still}`);
  return m.offset ? { ...b, y: b.y - m.offset } : b;
};
const KIND = {
  phone: { vw: 390, vh: 844, top: 34, bezel: 11 },
  tablet: { vw: 820, vh: 1180, top: 28, bezel: 15 },
  laptop: { vw: 1440, vh: 810, top: 44, bezel: 0 },
};

/**
 * A phone, a tablet or a laptop window. Screens are stacked pictures (or small HTML screens) that fade in at their time
 * and can scroll. Taps and highlight rings sit on a screen and move with its scroll. The camera zooms the whole device,
 * or, with `inside`, the page inside a window that stays the same size.
 */
class Device {
  constructor(parent, { kind = 'phone', anchor, k, dark = false, statusTime = '', barBg = '#F9F7F2', wall = '', life = null, inside = false, address = FILM.address }) {
    Object.assign(this, KIND[kind], { kind, anchor, k, barBg, life, inside });
    const P = kind !== 'laptop';
    this.root = el('div', `device ${kind}${dark ? ' dark' : ''}`, parent);
    this.body = el('div', 'device-body', this.root);
    this.body.style.cssText = `width:${this.vw}px;height:${this.vh + this.top}px;border-width:${this.bezel}px`;
    this.bar = el('div', 'device-bar', this.body, P
      ? `<span class="sb-time">${statusTime}</span><span class="sb-icons"><i class="sig"></i><i class="wifi"></i><i class="bat"></i></span>`
      : `<span class="dots"><i></i><i></i><i></i></span><span class="address"><i class="lock"></i>${address}</span>`);
    this.bar.style.height = this.top + 'px';
    if (wall) this.body.classList.add(wall);
    const view = el('div', 'device-view', this.body);
    view.style.cssText = `top:${this.top}px;width:${this.vw}px;height:${this.vh}px`;
    this.view = el('div', 'device-content', view); // screens and marks live here, so an inside zoom moves them together
    this.view.style.cssText = `width:${this.vw}px;height:${this.vh}px`;
    this.glass = el('div', 'device-off', this.body); // a dark sheet for a screen that is switched off
    this.screens = []; this.marks = []; this.camera = [[0, this.home]];
    if (life && life.slide) sound(life.from + 0.05, 'slide');
    this.pose = null;  // optional keyframes { x, y, rot } on top of the anchor (a phone lying on a table)
    this.off = null;   // optional keyframes 0..1: how far the screen is switched off
  }
  setStatusTime(text) { const s = this.bar.querySelector('.sb-time'); if (s) s.textContent = text; }
  _push(s) { this.screens.push(s); return s; }
  /**
   * A still from stills/NAME.png. `scroll` is keyframes of page pixels scrolled. Parts that stay put on the real page
   * (top bar, bottom bar, chat icon) are drawn in place over it: all of them, or only those named in `fixed`.
   * `video` plays the home banner's frames under the banner's own words. `zoom` is keyframes { s, x, y } for a pinch
   * zoom inside the screen. `lift` is the time it slides away upward (a lock screen).
   */
  image(name, { from, fade = 0.16, scroll = null, slide = false, fixed = null, barBg = null, barFg = null, pop = null, lift = null, zoom = null, video = null, rise = false }) {
    const m = STILLS[name]; if (!m) throw new Error('no still ' + name);
    const wrap = el('div', 'screen', this.view);
    const inner = el('div', 'page', wrap); inner.style.width = this.vw + 'px';
    for (const tile of m.tiles || [{ y: 0, file: name + '.png' }]) {
      const img = el('img', '', inner); img.dataset.src = `stills/${tile.file}`;
      img.style.cssText = `top:${tile.y}px;width:${this.vw}px`;
    }
    const s = { name, from, fade, scroll, slide, wrap, inner, fixedEls: [], barBg, barFg, pop, lift, zoom, rise };
    if (video && m.hero) {
      const h = m.hero, place = `left:${h.x}px;top:${h.y}px;width:${h.w}px;height:${h.h}px`;
      const v = el('img', 'vid', inner); v.style.cssText = place;
      const top = el('img', 'vid', inner); top.dataset.src = `stills/${name}--herotop.png`; top.style.cssText = place;
      s.video = { ...video, img: v, shown: -1 };
    }
    for (const key of fixed || Object.keys(m.fixed || {})) {
      const b = m.fixed?.[key]; if (!b) continue;
      const f = el('img', 'fixed', wrap); f.dataset.src = `stills/${name}--${key}.png`;
      f.style.cssText = `left:${b.x}px;top:${b.y}px;width:${b.w}px;height:${b.h}px`;
      s.fixedEls.push({ f, b });
    }
    return this._push(s);
  }
  /** A small hand-built screen (lock screen, inbox, chat). The html is laid out at the device's own pixel size. */
  html(key, html, { from, fade = 0.16, scroll = null, slide = false, barBg = null, barFg = null, pop = null, clear = false, lift = null, rise = false }) {
    const wrap = el('div', `screen html${clear ? ' clear' : ''}`, this.view);
    const inner = el('div', 'screen-html', wrap, html);
    return this._push({ name: key, from, fade, scroll, slide, wrap, inner, fixedEls: [], barBg, barFg, pop, lift, rise });
  }
  /** Camera value that centres a named part of a screen at zoom s. `at` is the time, to read the scroll there. */
  look(screen, key, s, at, { dx = 0, dy = 0 } = {}) {
    const b = typeof key === 'string' ? box(screen.name, key) : key;
    return { s, cx: b.x + b.w / 2 + dx, cy: b.y + b.h / 2 - this.scrollOf(screen, at) + this.top + dy };
  }
  /** The whole device, centred on its anchor. */
  get home() { return { s: 1, cx: this.vw / 2, cy: (this.vh + this.top) / 2 }; }
  /** Camera value at zoom s with the device's top edge `m` pixels from the top of the frame: closer, easier to read. */
  topAt(s, m = 56) { return { s, cx: this.vw / 2, cy: (this.anchor.y - m) / (this.k * s) - this.bezel }; }
  /** The same with its bottom edge `m` pixels from the bottom of the frame. */
  bottomAt(s, m = 56) { return { s, cx: this.vw / 2, cy: this.bezel + this.top + this.vh - (STAGE.H - m - this.anchor.y) / (this.k * s) }; }
  /** Camera value at zoom s that puts screen row y (after scrolling) at height `fy` of the frame (0 top, 1 bottom). */
  rowAt(s, y, fy = 0.5) { return { s, cx: this.vw / 2, cy: y + this.top - (STAGE.top + (STAGE.H - STAGE.top) * fy - this.anchor.y) / (this.k * s) }; }
  scrollOf(screen, t) { return screen.scroll ? kf(t, screen.scroll) : 0; }
  /** A soft circle where a finger lands. x and y are page pixels on that screen. */
  tap(screen, t, x, y, fixed = false) { const e = el('div', 'tap', this.view); this.marks.push({ type: 'tap', screen, t, x, y, e, fixed }); sound(t, 'tap'); }
  /** A tap on a part that stays put while the page scrolls (x and y on the screen, not the page). */
  tapFixed(screen, t, x, y) { this.tap(screen, t, x, y, true); }
  tapPart(screen, t, key, { fx = 0.5, fy = 0.5 } = {}) { const b = STILLS[screen.name].fixed[key]; this.tap(screen, t, b.x + b.w * fx, b.y + b.h * fy, true); }
  tapBox(screen, t, key, { fx = 0.5, fy = 0.5 } = {}) { const b = typeof key === 'string' ? box(screen.name, key) : key; this.tap(screen, t, b.x + b.w * fx, b.y + b.h * fy); }
  /** A ring round a part of the screen, from one time to another. `wash` fills it softly instead (a list row). */
  ring(screen, from, to, b, { pad = 6, radius = 10, wash = false, fixed = false, cover = '' } = {}) { const e = el('div', `ring${wash ? ' wash' : ''}${cover ? ' cover' : ''}`, this.view); this.marks.push({ type: 'ring', screen, from, to, b, pad, radius, e, fixed, cover }); }
  ringBox(screen, from, to, key, opts) { this.ring(screen, from, to, box(screen.name, key), opts); }
  ringPart(screen, from, to, key, opts = {}) { this.ring(screen, from, to, STILLS[screen.name].fixed[key], { ...opts, fixed: true }); }
  draw(t) {
    const alive = this.life ? window01(t, this.life.from, this.life.to, this.life.fade ?? 0.4) : 1;
    this.root.style.display = alive > 0 ? 'block' : 'none';
    if (alive <= 0) return null;
    let wait = null;
    const list = this.screens;
    for (let i = 0; i < list.length; i++) {
      const s = list[i], next = list[i + 1];
      const a = ramp(t, s.from, s.fade || 1e-3);
      const lifted = s.lift != null ? ramp(t, s.lift, 0.5, 'inOut') : 0;
      const gone = s.lift != null ? lifted >= 1 : (next ? t >= next.from + (next.fade || 0) + 0.02 : false);
      s.visible = a > 0 && !gone;
      s.wrap.style.display = s.visible ? 'block' : 'none';
      if (!s.visible) continue;
      s.wrap.style.opacity = a;
      s.wrap.style.zIndex = s.lift != null ? 2 : '';
      const y = this.scrollOf(s, t);
      const dx = s.slide ? (1 - a) * 46 : 0;
      let tr = `translate(${dx}px, ${-y}px)`;
      if (s.zoom) { const z = kf(t, s.zoom); tr = `translate(${this.vw / 2 - z.x * z.s}px, ${this.vh / 2 - z.y * z.s}px) scale(${z.s})`; }
      s.inner.style.transform = tr;
      // a sticky bar that starts lower on the page (under an offer strip) rides up with the scroll until it sticks
      for (const { f, b } of s.fixedEls) if (b.stick != null) f.style.top = Math.max(b.stick, b.y - y) + 'px';
      let wt = '';
      if (s.pop) { s.wrap.style.transformOrigin = `${s.pop.x}px ${s.pop.y}px`; wt = `scale(${0.55 + 0.45 * a})`; }
      if (s.rise) wt = `translateY(${(1 - a) * 70}px)`;
      if (s.lift != null) wt = `translateY(${-lifted * (this.vh + 40)}px)`;
      s.wrap.style.transform = wt;
      if (a > 0.5 && lifted < 0.5) { this.bar.style.background = s.barBg || this.barBg; this.bar.style.color = s.barFg || '#16181a'; }
      if (s.video) {
        const v = s.video, n = ((Math.floor((t - (v.t0 || 0)) * v.fps) % v.count) + v.count) % v.count + 1;
        if (n !== v.shown) { v.shown = n; v.img.src = `${v.prefix}${String(n).padStart(3, '0')}.jpg`; wait = v.img.decode().catch(() => {}); }
      }
    }
    for (const m of this.marks) {
      const y = m.fixed ? 0 : this.scrollOf(m.screen, t);
      if (m.type === 'tap') {
        const x = (t - m.t) / 0.55;
        const on = x >= -0.25 && x <= 1 && m.screen.visible;
        m.e.style.display = on ? 'block' : 'none';
        if (!on) continue;
        const p = x < 0 ? 0 : EASE.out(x);
        const r = 26 + p * 20;
        m.e.style.cssText = `display:block;left:${m.x - r}px;top:${m.y - y - r}px;width:${2 * r}px;height:${2 * r}px;opacity:${x < 0 ? (x + 0.25) / 0.25 * 0.5 : 0.5 * (1 - p)}`;
      } else {
        const a = window01(t, m.from, m.to, 0.22);
        const on = a > 0 && m.screen.visible;
        m.e.style.display = on ? 'block' : 'none';
        if (!on) continue;
        const grow = m.cover ? 0 : (1 - ramp(t, m.from, 0.35)) * 6;
        m.e.style.cssText = `display:block;left:${m.b.x - m.pad - grow}px;top:${m.b.y - y - m.pad - grow}px;width:${m.b.w + 2 * (m.pad + grow)}px;height:${m.b.h + 2 * (m.pad + grow)}px;border-radius:${m.radius}px;opacity:${a}${m.cover ? `;background:${m.cover}` : ''}`;
      }
    }
    this.root.style.opacity = alive;
    const c = kf(t, this.camera);
    let k = this.k * Math.min(c.s, this.maxS || 99), cx = c.cx, cy = c.cy;   // maxS: how far a push-in may go before the device is wider than the picture
    if (this.inside) {
      // the window keeps its size: the page inside it zooms, and never shows an empty edge
      const s = c.s, tx = clamp(this.vw / 2 - c.cx * s, this.vw - this.vw * s, 0), ty = clamp(this.vh / 2 - (c.cy - this.top) * s, this.vh - this.vh * s, 0);
      this.view.style.transform = `translate(${tx}px, ${ty}px) scale(${s})`;
      k = this.k; cx = this.vw / 2; cy = (this.vh + this.top) / 2;
    }
    let x = this.anchor.x - k * (this.bezel + cx), y0 = this.anchor.y - k * (this.bezel + cy), turn = '';
    if (this.pose) {
      // a turn is about the middle of the device, so a phone lying on a table stays where it is put
      const p = kf(t, this.pose), mx = this.bezel + this.vw / 2, my = this.bezel + (this.vh + this.top) / 2;
      x += p.x || 0; y0 += p.y || 0;
      if (p.rot) turn = ` translate(${mx}px, ${my}px) rotate(${p.rot}deg) translate(${-mx}px, ${-my}px)`;
    }
    if (this.life && this.life.slide) x += (1 - ramp(t, this.life.from, 0.6, 'outQuint')) * this.life.slide;
    this.root.style.transform = `translate(${x}px, ${y0}px) scale(${k})${turn}`;
    this.glass.style.opacity = this.off ? kf(t, this.off) : 0;
    return wait;
  }
}

/** The words beside the device: a small clock chip that stays, and headlines that swap in one place under it. */
class Caption {
  constructor(parent, { x, y, w, align = 'left', dark = false, size = 1 }) {
    this.root = el('div', `caption ${align}${dark ? ' dark' : ''}`, parent);
    this.root.style.cssText = `left:${x}px;top:${y}px;width:${w}px;--size:${size}`;
    const chips = el('div', 'chips', this.root);
    this.chip = el('div', 'chip', chips, '<i></i><span></span>');
    this.whoBox = el('div', 'whos', chips);
    this.lines = el('div', 'lines', this.root);
    this.items = []; this.whos = [];
  }
  /** A second chip beside the clock that says whose screen is showing: you, or your customer. */
  who(text, from, to) { const e = el('div', `chip who${/customer/i.test(text) ? ' other' : ''}`, this.whoBox); e.textContent = text; this.whos.push({ e, from, to }); return this; }
  clock(text, from) { this.clockAt = from; this.chip.querySelector('span').textContent = text; return this; }
  /**
   * A headline from one time to another. Parts split with " · " can arrive one by one (`stagger`: a time for each)
   * and sit on lines of their own (`stack`). `sub` is a small line under it.
   */
  say(text, from, to, { sub = '', stagger = null, stack = false, small = false, list = null } = {}) {
    const e = el('div', `line${small ? ' small' : ''}${stack ? ' stack' : ''}`, this.lines);
    const h = el('h2', '', e);
    const all = text.split(' · ');
    const parts = all.map((p, i) => { const s = el('span', 'part', h); s.textContent = p; if (i < all.length - 1 && !stack) el('span', 'sep', h).textContent = ' · '; return s; });
    if (sub) el('p', '', e).textContent = sub;
    if (list) { const ul = el('ul', '', e); for (const item of list) parts.push(el('li', '', ul, `<span>${item}</span>`)); }
    this.items.push({ e, parts, from, to, stagger });
    return this;
  }
  draw(t) {
    const on = this.clockAt != null;
    this.chip.style.display = on ? '' : 'none';
    this.chip.style.opacity = on ? ramp(t, this.clockAt, 0.4) : 0;
    this.chip.style.transform = `translateY(${(1 - ramp(t, this.clockAt ?? 0, 0.5)) * 10}px)`;
    for (const w of this.whos) { const a = window01(t, w.from, w.to, 0.3); w.e.style.display = a > 0 ? 'inline-flex' : 'none'; w.e.style.opacity = a; }
    for (const it of this.items) {
      const a = window01(t, it.from, it.to, 0.28);
      it.e.style.display = a > 0 ? 'block' : 'none';
      if (a <= 0) continue;
      it.e.style.opacity = a;
      it.e.style.transform = `translateY(${(1 - ramp(t, it.from, 0.5, 'outQuint')) * 22}px)`;
      it.parts.forEach((p, i) => {
        if (!it.stagger) return;
        const pa = 0.22 + 0.78 * ramp(t, it.stagger[i] ?? it.from, 0.3);
        p.style.opacity = pa;
        if (p.nextSibling && p.nextSibling.className === 'sep') p.nextSibling.style.opacity = pa * 0.55;
      });
    }
  }
}

/** One scene: its own layer, a background, and whatever it builds. It fades in at `from` and stays until `to`. */
class Scene {
  constructor(stage, { id, from, to, bg, dark = false, fade = 0.45, cut = false, hold = null }) {
    this.id = id; this.from = from; this.to = to; this.fade = fade; this.dark = dark;
    this.cut = cut; this.hold = hold ?? fade;   // cut: on from its first frame. hold: how long it stays under the next scene
    this.root = el('div', `scene${dark ? ' dark' : ''}`, stage);
    this.root.style.background = bg;
    this.parts = []; this.loaded = false;
  }
  add(part) { this.parts.push(part); return part; }
  onDraw(fn) { this.parts.push({ draw: fn }); }
  /** Pictures are attached only while the scene is on, so a four-minute film does not hold every still in memory. */
  load(on) {
    if (on === this.loaded) return [];
    this.loaded = on;
    const waits = [];
    for (const img of this.root.querySelectorAll('img[data-src]')) {
      if (on) { img.src = img.dataset.src; waits.push(img.decode().catch(() => {})); } else img.removeAttribute('src');
    }
    return waits;
  }
  draw(t) {
    const on = t >= this.from - 0.001 && t < this.to + this.hold;
    const waits = this.load(on);
    this.root.style.display = on ? 'block' : 'none';
    if (on) {
      this.root.style.opacity = this.cut ? 1 : ramp(t, this.from, this.fade, 'inOut') || 0.0001;
      for (const p of this.parts) { const w = p.draw(t); if (w && w.then) waits.push(w); }
    }
    return waits;
  }
}

const SCENES = [];
const OVERLAYS = []; // drawn every frame, above the scenes (brand mark, day line)
window.setT = async t => {
  const waits = [];
  for (const s of SCENES) waits.push(...s.draw(t));
  for (const o of OVERLAYS) o.draw(t);
  if (waits.length) await Promise.all(waits);
  return true;
};
window.whenReady = async () => { await window.built; await document.fonts.ready; return true; };
