// Hand-made phone screens for moments that are not the website: a lock screen, a home screen, a mail app.
// Copy the words of every email from the website's own code, so the film shows what really gets sent.
'use strict';
const M = {
  /** A lock screen. `notes` are notifications: [{ who, time, subject, preview }]. */
  lock: (time, day, notes = []) => `<div class="m m-wall m-lock"><div class="day">${day}</div><div class="time">${time}</div><div class="notes">${notes.map((n, i) => `<div class="note" data-note="${i}"><div class="av">${FILM.initial}</div><div><div class="who"><span>${n.who}</span><time>${n.time}</time></div><div class="sub">${n.subject}</div><div class="pre">${n.preview}</div></div></div>`).join('')}</div><div class="bar"></div></div>`,
  /** A plain home screen. No other company's app is drawn: the tiles are shapes only. */
  home: badge => {
    const tiles = [['#E9B872', '50%'], ['#7FB7BE', '6px'], ['#D98880', '50%'], ['#8E9AAF', '6px'], ['#9CB380', '6px'], null, ['#B39DDB', '50%'], ['#F2A65A', '6px'], ['#6C8EAD', '50%'], ['#C9ADA7', '6px'], ['#84A59D', '50%'], ['#E5989B', '6px']];
    const cell = t => (t ? `<div class="app"><b style="--c:${t[0]};--r:${t[1]}"></b>&nbsp;</div>` : `<div class="app real" id="m-admin"><b>${badge ? `<u>${badge}</u>` : ''}</b>${FILM.adminLabel}</div>`);
    const dock = [['#5B8E7D', '50%'], ['#BC4B51', '6px'], ['#F4A259', '50%'], ['#5C7AEA', '6px']].map(t => `<div class="app"><b style="--c:${t[0]};--r:${t[1]}"></b></div>`).join('');
    return `<div class="m m-wall m-home"><div class="grid">${tiles.map(cell).join('')}</div><div class="dock">${dock}</div></div>`;
  },
  /** rows: [{ who, time, subject, preview, fresh }] */
  inbox: (rows, note) => `<div class="m m-mail"><header><h1>Inbox</h1><small>${note}</small></header><div class="find">Search mail</div>${rows.map((r, i) => `<div class="row${r.fresh ? ' new' : ''}" data-row="${i}"><div class="av">${r.who === FILM.name ? FILM.initial : r.who[0]}</div><div><div class="who"><span>${r.who}</span><time>${r.time}</time></div><div class="sub">${r.subject}</div><div class="pre">${r.preview}</div></div></div>`).join('')}</div>`,
  /**
   * One opened email. `lines` are its paragraphs. [[text]] is drawn as a link, {{text}} as the email's button,
   * ((text)) as a discount code in its dashed box, and a line that starts with "~" as the small print at the end.
   */
  email: ({ subject, who, to, time, lines }) => `<div class="m m-read"><div class="back">‹ Inbox</div><h1>${subject}</h1><div class="from"><div class="av">${FILM.initial}</div><div><b>${who}</b><span>to ${to}</span></div><time>${time}</time></div><div class="body">${lines.map(l => {
    const small = l[0] === '~';
    const text = (small ? l.slice(1) : l).replace(/\[\[(.+?)\]\]/g, '<a data-link>$1</a>').replace(/\{\{(.+?)\}\}/g, '<a class="btn" data-link>$1</a>').replace(/\(\((.+?)\)\)/g, '<span class="code" data-code>$1</span>');
    return `<p${small ? ' class="why"' : ''}>${text}</p>`;
  }).join('')}</div></div>`,
  /**
   * A plain chat screen. `bubbles`: [{ me, html, time }]. `draft` is what sits typed in the message box.
   * Words wrapped in <mark> can be lit up from the scene.
   */
  chat: ({ name, sub, initial, bubbles = [], draft = '' }) => `<div class="m m-chat"><header><span class="bk">‹</span><div class="av">${initial}</div><div><b>${name}</b><span>${sub}</span></div></header><div class="talk"><div class="day">Today</div>${bubbles.map((b, i) => `<div class="bub ${b.me ? 'me' : 'them'}" data-bub="${i}">${b.html}<time>${b.time}</time></div>`).join('')}</div><footer><div class="draft${draft ? '' : ' hint'}">${draft}</div><div class="send"></div></footer><div class="keys">${['qwertyuiop', 'asdfghjkl', 'zxcvbnm'].map(r => `<div>${[...r].map(k => `<b>${k}</b>`).join('')}</div>`).join('')}<div><b class="wide">123</b><b class="space"></b><b class="wide">return</b></div></div></div>`,
};
/** Where a part of a hand-made screen sits, in that screen's own pixels. Call after it is in the page. */
function partBox(screen, selector) {
  const wrap = screen.wrap, was = wrap.style.display, t = screen.inner.style.transform;
  wrap.style.display = 'block'; screen.inner.style.transform = 'none';
  let n = wrap; const scales = [];
  // measure with every ancestor's transform taken off, so the numbers are the screen's own pixels
  for (let p = wrap; p && p.id !== 'stage'; p = p.parentElement) { scales.push([p, p.style.transform, p.style.display]); p.style.transform = 'none'; if (getComputedStyle(p).display === 'none') p.style.display = 'block'; }
  const a = screen.inner.getBoundingClientRect(), r = wrap.querySelector(selector).getBoundingClientRect();
  for (const [p, tr, d] of scales) { p.style.transform = tr; p.style.display = d; }
  wrap.style.display = was; screen.inner.style.transform = t;
  return { x: r.x - a.x, y: r.y - a.y, w: r.width, h: r.height };
}
