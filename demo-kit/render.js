// Renders one scene of the film as its own short video file, so a change to one scene never costs a full render.
// node render.js wide 7 [outdir]   Frames are JPEGs taken by stepping the page clock, 30 a second, piped to ffmpeg.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { spawn } = require('child_process');
const FPS = 30;
(async () => {
  const shape = process.argv[2] || 'wide'; const n = +process.argv[3]; const out = process.argv[4] || 'segments';
  fs.mkdirSync(out, { recursive: true });
  const [W, H] = shape === 'tall' ? [1080, 1920] : [1920, 1080];
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await (await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 })).newPage();
  let bad = 0; p.on('pageerror', e => { bad++; console.log('PAGE ERROR', e.message); });
  // the scene before is still fading out while this one fades in, so both are built
  const ids = [...new Set(JSON.parse(fs.readFileSync(path.join(__dirname, 'voice/cues.json'), 'utf8')).map(c => c.scene))];
  const before = ids[ids.indexOf(n) - 1];
  await p.goto('file://' + path.resolve(__dirname, 'stage/stage.html') + `?shape=${shape}&only=${before === undefined ? '' : before + ','}${n}`);
  await p.evaluate(() => window.whenReady());
  const { from, to } = await p.evaluate(n => { const s = SCENES.find(s => s.id === n); return { from: s.from, to: s.to }; }, n);
  const first = Math.ceil(from * FPS - 1e-6), end = Math.ceil(to * FPS - 1e-6);
  const file = `${out}/${shape}-${String(n).padStart(2, '0')}.mp4`;
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-g', String(FPS), '-bf', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
    '-video_track_timescale', '15360', '-movflags', '+faststart', file], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise(r => ff.on('close', r));
  const t0 = Date.now();
  for (let f = first; f < end; f++) {
    await p.evaluate(t => window.setT(t), f / FPS);
    const jpg = await p.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(jpg)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); const code = await done; await b.close();
  fs.writeFileSync(`${file}.json`, JSON.stringify({ scene: n, first, frames: end - first, pageErrors: bad, ffmpeg: code }));
  console.log(`scene ${n}: frames ${first} to ${end - 1} (${end - first}) in ${((Date.now() - t0) / 1000).toFixed(0)} s, page errors ${bad}, ffmpeg exit ${code}`);
  if (bad || code) process.exit(1);
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
