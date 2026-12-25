// The scenes of ONE website. This starter shows the four building blocks: an opening, a phone scene, a laptop scene and
// the ending. Replace it with the film's own scenes; examples/drape-room/scenes.js has 13 finished ones to borrow from.
'use strict';

// Opening: who the film is for. The first frame is complete, so it works as a thumbnail.
defScene(1, () => {
  const S = scene(1);
  const [, a, b, c] = rows(1);
  photoRail(S, FILM.photos, b.s - 0.3);
  const cap = caption(S, { w: TALL ? L.cap.w : 740 });   // clear of the photos
  nightRoom(S, (b.s + b.e) / 2, c.s - 0.45, [cap]);
  const ph = phone(S, { statusTime: '11:30', life: { from: b.s - 0.3, to: S.to + 3, slide: 90 } });
  ph.image('home', { from: S.from - 1 });
  ph.camera = [[0, ph.home]];
  cap.say('Own a jewellery store?', S.from - 1, b.s - 0.2);
  cap.say('Imagine your own website · Open day and night', b.s, c.s - 0.1, { stack: true, stagger: [b.s, (b.s + b.e) / 2] });
  cap.say('A look inside a website we built', c.s, S.to);
});

// A feature on the customer's phone: scroll, tap, next screen, ring round the part being named.
defScene(2, () => {
  const S = scene(2, { bg: BG.noon });
  const [, a, b] = rows(2);
  const ph = phone(S, { statusTime: '1:30' });
  const home = ph.image('home', { from: S.from, scroll: [[a.s, 0], [b.s - 0.6, STILLS.home.boxes.pick.y - 330, 'inOut']] });
  ph.tapBox(home, b.s - 0.25, 'pick');
  const ask = STILLS.item.boxes.ask;
  const next = ph.image('item', { from: b.s, fade: 0.24, slide: true, scroll: [[b.s + 0.7, 0], [b.s + 1.9, Math.max(0, ask.y - 420), 'inOut']] });
  ph.ringBox(next, b.s + 2.0, S.to + 1, 'ask');
  const cap = caption(S);
  cap.who(CUSTOMER, S.from, S.to);
  cap.say('Every piece, beautifully shown', a.s, b.s - 0.1);
  cap.say('One tap to ask about it', b.s, S.to);
});

// A wide screen: the camera zooms inside a laptop window that stays the same size.
defScene(3, () => {
  const S = scene(3);
  const [, a] = rows(3);
  const lap = laptop(S);
  lap.image('home-L', { from: S.from, scroll: [[a.s + 0.6, 0], [a.e + 0.4, 700, 'inOut']] });
  caption(S, L.lapCap).say('Ready for every screen', a.s, S.to);
});

// The ending: free preview, how to reach us, and the tagline on the end card.
defScene(4, () => {
  const S = scene(4, { fade: 0.6 });
  const [, a, b, end] = rows(4);
  const leave = end.s - 0.4;
  threeScreens(S, { laptop: 'home-L', tablet: 'home-T', phone: 'home' }, a.s, leave);
  contactLine(S, a.s + 0.9, leave);
  caption(S, L.lapCap).say('Free preview of your website', a.s, leave - 0.1);
  endCard(S, end);
});

startFilm();
