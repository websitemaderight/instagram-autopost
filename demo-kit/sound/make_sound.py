# The film's own music and sound effects, and the final mix with the voice track.
# Every sound is made here from sine waves, saw waves and noise. Nothing is sampled or copied, so there is nothing to license.
# python3 sound/make_sound.py wide|tall   reads sound/events-SHAPE.json and voice/voice.flac, writes sound/mix-SHAPE.wav
#
# film.json says which mood starts at which scene, such as "music": [[1, "open"], [2, "morning"], [3, "day"], [6, "customer"],
# [10, "evening"], [13, "night"], [14, "close"]]. The last one must be "close": it comes home to the main chord on the end card.
#   open      slow chords that fade right out, then a small shop-door bell just before the story's first line
#   morning   one warm chord and a few high notes        day, evening   unhurried notes over four chords
#   customer  a gentle run of notes                      night          low and still           close   fuller, then resolves
import json, os, subprocess, sys
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
VOICE = '../voice/voice.flac'
SHAPE = sys.argv[1] if len(sys.argv) > 1 else 'wide'   # the tall film can have a few taps of its own
ev = json.load(open(f'events-{SHAPE}.json')); MIX = f'mix-{SHAPE}.wav'
SCENE = {s['id']: s for s in ev['scenes']}
END = ev['scenes'][-1]['to']
N = int(round(END * SR))
rng = np.random.default_rng(13)

def buf(): return np.zeros((N, 2), np.float32)
def add(b, s, t, g=1.0, pan=0.0):
    i = int(round((t) * SR))
    if i < 0: s, i = s[-i:], 0
    s = s[:max(0, N - i)]
    if s.ndim == 1:
        b[i:i + len(s), 0] += s * (g * (1 - max(0, pan))); b[i:i + len(s), 1] += s * (g * (1 + min(0, pan)))
    else:
        b[i:i + len(s)] += s * g
def flt(x, lo=None, hi=None):
    f = np.fft.rfft(x, axis=0); w = np.fft.rfftfreq(len(x), 1 / SR)
    if x.ndim == 2: w = w[:, None]
    if hi: f = f / (1 + (w / hi) ** 4) ** .5
    if lo: f = f * (1 - 1 / (1 + (w / lo) ** 4) ** .5)
    return np.fft.irfft(f, len(x), axis=0)
T = lambda d: np.arange(int(SR * d)) / SR
hz = lambda n: 440 * 2 ** ((n - 69) / 12)

# ── instruments
def pad(notes, d, attack, release, fc):
    t = T(d)[:, None]
    x = sum(2 * ((t * hz(n + q) + rng.random(2)) % 1) - 1 for n in notes for q in (-.07, 0, .06))
    return flt(x / len(notes) / 3, hi=fc) * np.clip(t / attack, 0, 1) ** 1.4 * np.clip((d - t) / release, 0, 1) ** 1.4
def key(n, d=2.6, bright=.7):
    t = T(d); f = hz(n)
    return np.sin(2 * np.pi * f * t + 1.2 * bright * np.exp(-t * 5) * np.sin(2 * np.pi * f * t) + .2 * np.exp(-t * 18) * np.sin(2 * np.pi * 7 * f * t)) * np.exp(-t * 1.9) * np.clip(t / .006, 0, 1) * np.clip((d - t) / .1, 0, 1)
def bass(n, d):
    t = T(d); f = hz(n)
    return (np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t)) * np.clip(t / .25, 0, 1) * np.clip((d - t) / .7, 0, 1)
def bell(n, d=3.2):
    t = T(d); f = hz(n)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.0) + .22 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4.5) + .06 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 9)) * np.clip(t / .004, 0, 1) * np.clip((d - t) / .2, 0, 1)

# ── chords in D major: bass note, then four notes of the chord close together
D  = (38, [57, 61, 64, 66])   # D major 9
Bm = (35, [57, 59, 62, 66])   # B minor 7
G  = (31, [55, 59, 62, 66])   # G major 7
A  = (33, [57, 61, 64, 69])   # A
Fm = (30, [57, 61, 64, 66])   # F sharp minor 7
Em = (28, [55, 59, 62, 64])   # E minor 7
Dx = (38, [57, 62, 64, 66])   # D add 9, for the last chord
TOP = {id(D): 78, id(Bm): 74, id(G): 83, id(A): 76, id(Fm): 81, id(Em): 79, id(Dx): 81}

wet, keys, low, bells = buf(), buf(), buf(), buf()
PANS = (-.3, .3, -.15, .2)
def note(n, t, g, pan, d=2.6, bright=.7):
    add(keys, key(n, d, bright), t + rng.normal(0, .006), g * rng.uniform(.9, 1.08), pan)
def sparse(ns, a, b, g, d=3.4, bright=.5):
    """A few high notes spread over a stretch of time."""
    for i, n in enumerate(ns): note(n, a + .6 + (b - a - 1.2) * i / len(ns), g * (.8 if i % 2 == 0 else .65), rng.uniform(-.25, .25), d, bright)

MUSIC = [(SCENE[s]['from'], mood) for s, mood in ev['music']]
if MUSIC[-1][1] != 'close': sys.exit('the last mood in film.json "music" must be "close"')
PARTS = [(a, MUSIC[i + 1][0] if i + 1 < len(MUSIC) else END, mood) for i, (a, mood) in enumerate(MUSIC)]
last = ev['rows'][-1]['end']; card = ev['rows'][-1]['start'] - .35     # the end card arrives with the tagline
P1 = [D, Bm, G, A]; P2 = [G, A, Fm, Bm, G, A, D, D]
chord_at = [(0, G)]

def opening(a, b):
    b = max(r['end'] for r in ev['rows'] if r['end'] <= b) + .7; step = (b - a) / 4   # gone a little after the opening's last word
    for i, ((root, c), fc) in enumerate(((G, 850), (Em, 850), (Bm, 600), (A, 1000))): add(wet, pad(c, step + (1.6 if i < 3 else 0), 1.4, 1.8, fc), a + i * step, .56)
    sparse((74, 78, 83, 76, 79, 74, 66, 73, 76, 81), a, b - 1.2, .06)
    t = min(r['start'] for r in ev['rows'] if r['start'] > b)                       # then quiet, a door bell, and the story's first line over fresh music
    ev['sounds'].append({'t': t - .3, 'kind': 'door'})
    for i, n in enumerate((62, 69, 74, 78)): note(n, t - .12 + .06 * i, .05, (-.25, .2, -.1, .15)[i], 3.6, .5)
def morning(a, b):
    half = (b - a) * .47
    add(wet, pad(Dx[1], half + 1.6, 2.0, 2.2, 850), a, .5); add(wet, pad(G[1], b - a - half + 1.6, 1.8, 1.8, 850), a + half, .5)
    sparse((74, 81, 78, 83, 78, 76), a + .6, b, .075)
def beat(a, b, mood):
    bars = max(1, round((b - a) / 4.0)); BAR = (b - a) / bars; q = BAR / 4
    for k in range(bars):
        t = a + k * BAR; root, c = ch = (P2[k % 8] if mood == 'customer' else P1[k % 4]); chord_at.append((t, ch))
        add(wet, pad(c, BAR + 1.6, 1.4, 1.8, {'day': 900, 'customer': 1100, 'evening': 850}[mood]), t, .5)
        add(low, bass(root + 12, BAR), t, .085)                          # an octave up, so small speakers can play it
        if mood == 'customer':
            for i, (j, up, g) in enumerate(((0, 0, 1), (2, 0, .5), (1, 12, .7), (2, 0, .5), (3, 0, .8), (2, 0, .5), (1, 12, .7), (3, 0, .5))):
                note(c[j] + up, t + i * q / 2, .045 * g, PANS[j], 2.0, .55)
            add(bells, bell(TOP[id(ch)]), t, .028, .15 if k % 2 else -.15)
        else:
            pat = ((0, 3, 0, 1), (1, 1, 12, .7), (2.5, 2, 12, .8)) if k % 2 == 0 else ((0, 2, 0, .9), (1.5, 0, 12, .7), (2, 3, 0, .75), (3, 1, 12, .6))
            for bt, j, up, g in pat: note(c[j] + up, t + bt * q, .062 * g, PANS[j])
            if mood == 'evening' and k % 2 == 0: add(bells, bell(TOP[id(ch)], 4.0), t + 2 * q, .026, -.1)
def night(a, b):
    half = (b - a) / 2
    add(wet, pad(Bm[1], half + 1.8, 1.6, 2.0, 600), a, .46); add(wet, pad(G[1], half + 1.6, 1.8, 2.0, 600), a + half, .46)
    add(low, bass(47, half), a, .06); add(low, bass(43, half), a + half, .06)
    sparse((66, 74, 71, 69), a, b, .055, 3.6, .4)
def close(a, b):
    nb = max(1, round((card - a) / 4.0)); CB = (card - a) / nb; q = CB / 4
    chords = {1: [A], 2: [G, A], 3: [D, G, A], 4: [D, Bm, G, A], 5: [D, Bm, G, Em, A]}.get(nb) or ([D, Bm, G, A] * nb)[:nb - 2] + [G, A]
    for k, ch in enumerate(chords):
        root, c = ch; t = a + k * CB
        add(wet, pad(c, CB + 1.6, 1.2, 1.8, 1250), t, .52); add(low, bass(root + 12, CB), t, .095)
        for bt, j, up, g in ((0, 3, 0, 1), (0, 0, 0, .6), (1, 1, 12, .75), (2, 2, 12, .85), (2.5, 3, 0, .6), (3, 1, 12, .7), (3.5, 2, 0, .5)):
            note(c[j] + up, t + bt * q, .064 * g, PANS[j])
        add(bells, bell(TOP[id(ch)], 4.0), t, .032, .12 if k % 2 else -.12)
    tail = b - card
    add(wet, pad(Dx[1], tail + .2, 1.0, 3.0, 1400), card, .56); add(wet, pad([45, 50], tail + .2, 1.2, 3.0, 700), card, .3)
    add(low, bass(50, tail), card, .1); add(low, bass(38, tail), card, .07)
    for i, n in enumerate((50, 57, 62, 66, 69, 74)): note(n, card + .055 * i, .07, (-.3, .25, -.15, .2, -.1, .1)[i], 5.0, .7)
    add(bells, bell(86, 5.0), card + .3, .05, .1); add(bells, bell(81, 5.0), card + .36, .035, -.15)
    for i, n in enumerate((62, 69, 74, 78, 81)): note(n, last + .35 + .07 * i, .06, (-.25, .2, -.1, .15, 0)[i], 4.0, .5)   # the last word, then one more soft chord
    add(bells, bell(90, 4.0), last + .7, .03, .1)
MOODS = {'open': opening, 'morning': morning, 'night': night, 'close': close, **{m: (lambda a, b, m=m: beat(a, b, m)) for m in ('day', 'customer', 'evening')}}
for a, b, mood in PARTS: MOODS[mood](a, b)
for s in ev['scenes'][1:]:                                               # a soft bell where each scene begins, in tune with the chord there
    ch = [c for t, c in chord_at if t <= s['from'] + .01][-1]; add(bells, bell(TOP[id(ch)], 4.2), s['from'] + .05, .05, .2 if s['id'] % 2 else -.2)

# ── room: one soft reverb for the keys, bells and part of the pads
def reverb(x, secs=2.4, decay=3.2):
    L = int(SR * secs); ir = np.stack([flt(rng.standard_normal(L) * np.exp(-np.arange(L) / SR * decay), 220, 4500) for _ in 'LR'], 1)
    ir /= np.sqrt((ir ** 2).sum(0)); H = 1 << 19; Z = 1 << 20; F = np.fft.rfft(ir, Z, axis=0); out = np.zeros((len(x) + Z, 2), np.float32)
    for i in range(0, len(x), H):
        out[i:i + Z] += np.fft.irfft(np.fft.rfft(x[i:i + H], Z, axis=0) * F, Z, axis=0)
    return out[:len(x)]
music = wet + keys + low + bells + .5 * reverb(wet * .55 + keys + bells * 1.2)
music *= .7 / np.abs(music).max()
k = int(SR * 1.8); music[-k:] *= (np.linspace(1, 0, k)[:, None] ** 1.4).astype(np.float32)
k = int(SR * .6); music[:k] *= np.linspace(0, 1, k)[:, None].astype(np.float32)

# ── sound effects, placed where the picture taps, slides and chimes
def tap():
    t = T(.07); return np.sin(2 * np.pi * (700 + 900 * np.exp(-t * 70)) * t) * np.exp(-t * 85) * .7 + flt(rng.standard_normal(len(t)), lo=2500, hi=7000) * np.exp(-t * 260) * .35
def slide():
    t = T(.5); e = np.sin(np.pi * t / .5) ** 2; n = rng.standard_normal(len(t)); m = (t / .5)[:]
    return (flt(n, 300, 1100) * (1 - m) + flt(n, 900, 3800) * m) * e
def chime(ns, gap=.11, d=1.3):
    out = np.zeros(int(SR * (d + gap * len(ns))))
    for i, n in enumerate(ns):
        b = bell(n, d) ; j = int(SR * gap * i); out[j:j + len(b)] += b * (1 if i else .85)
    return out
def sent():
    t = T(.16); f = 420 + 520 * (t / .16) ** .7; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .16) ** 1.5
def door():
    # a small brass bell over a shop door: three light strikes, each softer than the last
    out = np.zeros(int(SR * 2.6)); f = hz(93)
    for at, g in ((0, 1.0), (.16, .6), (.34, .36)):
        t = T(2.6 - at)
        x = sum(a * np.sin(2 * np.pi * f * r * t + p) * np.exp(-t * d) for r, a, d, p in ((1, 1, 3.4, 0), (1.004, .5, 3.4, 1), (2.76, .42, 6, 0), (5.4, .2, 10, 0), (.5, .16, 2.6, 0)))
        out[int(SR * at):] += g * x * np.clip(t / .002, 0, 1)
    return out
def off():
    t = T(.12); f = 240 - 110 * (t / .12); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38) * np.clip(t / .003, 0, 1)
MAKE = {'tap': (tap, .05), 'slide': (slide, .028), 'chime': (lambda: chime((81, 86)), .085), 'order': (lambda: chime((74, 78, 81, 86), .1, 1.6), .1), 'sent': (sent, .06), 'off': (off, .08), 'door': (door, .08)}
dry = buf()
for s in ev['sounds']:
    make, g = MAKE[s['kind']]; x = make(); x = x / np.abs(x).max()
    add(dry, x, s['t'], g * (rng.uniform(.85, 1.05) if s['kind'] == 'tap' else 1), rng.uniform(-.12, .12))
sfx = dry + .18 * reverb(dry, 1.2, 6.0)

# ── the mix: the voice stays as approved; the music sits under it and comes up a little in the pauses
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', VOICE, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
voice = np.zeros(N, np.float32); v = np.frombuffer(raw, np.float32)[:N]; voice[:len(v)] = v
def write(name, x):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', name], input=x.astype('<f4').tobytes(), check=True)
def lufs(name, a=None, b=None):
    cut = (['-ss', str(a), '-t', str(b - a)] if a is not None else [])
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *cut, '-i', name, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tailtxt = out[out.rfind('Summary:'):]; I = float(tailtxt.split('I:')[1].split('LUFS')[0]); P = float(tailtxt.split('Peak:')[1].split('dBFS')[0]); return I, P
write('music-raw.wav', music)
BED, LIFT = -31.5, 5.0          # loudness of the music under the voice (18 below it), and how far it rises in a pause
OUT = -14.0                     # loudness of the finished sound track
I, _ = lufs('music-raw.wav')
music *= 10 ** ((BED + LIFT - I) / 20)
hop = SR // 100; p = np.sqrt(np.add.reduceat(voice ** 2, np.arange(0, N, hop)) / hop)
talking = (p > 10 ** (-46 / 20)).astype(float); talking = np.maximum.reduce([np.roll(talking, -i) for i in range(0, 18)])   # duck a little before each line
g = np.empty(len(talking)); cur = 1.0; down = 10 ** (-LIFT / 20)
for i, on in enumerate(talking):
    target = down if on else 1.0; rate = .09 if target < cur else .012; cur += (target - cur) * rate; g[i] = cur
gain = np.interp(np.arange(N), np.arange(len(g)) * hop, g).astype(np.float32)
t = np.arange(N) / SR; gain *= (1 + .5 * np.clip((t - last) / 1.2, 0, 1)).astype(np.float32)   # the last few seconds belong to the music
bed = music * gain[:, None]
mix = np.stack([voice, voice], 1) + bed + sfx
write(MIX, mix); trim = 10 ** ((OUT - lufs(MIX)[0]) / 20)
write('voice.wav', np.stack([voice, voice], 1) * trim); write('music.wav', bed * trim); write('sfx.wav', sfx * trim); write(MIX, mix * trim)
quiet = 1 - talking.mean(); print('voice is silent for %.1f s of %.1f; music gain under voice %.2f, in pauses up to %.2f' % (quiet * END, END, g[talking > 0].mean(), g.max()))
for name in ('voice.wav', 'music.wav', 'sfx.wav', MIX): print(name, 'loudness %.1f LUFS, peak %.1f dBFS' % lufs(name))
