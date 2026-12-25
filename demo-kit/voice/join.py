"""Joins the takes in voice/raw/ into one voice track, and writes when each line is spoken. The whole film follows these times.
python3 voice/join.py   -> voice/voice.flac, voice/cues.json

A scene is read from the take <takes>-sNN. A row that was never in it names its own recording with "take" (such as
"tagline"). A row recorded again later names the new recording with "retake": the old reading is cut out of the scene's take. When a cut lands in the wrong pause, put the right one in script.json: "cuts": {"2": [5.83, 6.05]} on the scene
(the pause after row 2, in seconds of that take). "max_pause" on a scene or a row shortens long pauses inside its lines."""
import glob, json, sys
import numpy as np
from common import *
MIN_GAP, SCENE_GAP = .55, 1.0        # shortest pause after a line that ends a sentence; pause between scenes ("gap_before" overrides)
LEAD_IN, TAIL, TARGET = .6, .6, -16.0
words = load('voice/words.json', {})
def find(k):
    hit = glob.glob(at(f'voice/raw/{k}.*')) or (glob.glob(at('brand/tagline-*.flac')) if k == 'tagline' else [])
    if not hit: sys.exit(f'no recording voice/raw/{k}.*')
    return hit[0]
def heard(k):
    """The words of a take with their times, or None when it has not been transcribed."""
    if k not in words: return None
    if words[k]['of'] != stamp(find(k)): sys.exit(f'{k} was recorded again after it was transcribed: run voice/transcribe.py')
    return words[k]['words']
def split(k, rows, fixed={}):
    """The sound of each row of one take ({row number: text}), cut in the middle of the pause between them, with the quiet left at each end."""
    x = pcm(find(k)); sil = silences(x); dur = len(x) / SR
    loud = [s for s in silences(x, -50, .01)]
    lead = loud[0][1] if loud and loud[0][0] <= .01 else 0; tail = loud[-1][0] if loud and loud[-1][1] >= dur - .03 else dur
    lead, tail = max(0, lead - .04), min(dur, tail + .08)
    w = heard(k); nums = list(rows); n = [len(letters(r)) for r in rows.values()]; cuts = []
    for i in range(len(rows) - 1):
        if str(nums[i]) in fixed: cuts.append(tuple(fixed[str(nums[i])])); continue
        frac = sum(n[:i + 1]) / sum(n); guess = lead + frac * (tail - lead)
        if w:
            total, c = sum(len(letters(t[2])) for t in w), 0
            for t in w:
                c += len(letters(t[2]))
                if c / total >= frac - 1e-9: guess = t[1]; break
        near = [s for s in sil if s[0] > lead + .05 and s[1] < tail - .05 and abs(sum(s) / 2 - guess) < 1.2 and (not cuts or s[0] > cuts[-1][1])]
        if not near: sys.exit(f'{k}: no pause near {guess:.2f} s between rows {nums[i]} and {nums[i + 1]}. Set "cuts" for this scene.')
        cuts.append(max(near, key=lambda s: (s[1] - s[0]) - .35 * abs(sum(s) / 2 - guess)))
    edges = [lead] + [sum(c) / 2 for c in cuts] + [tail]
    return [dict(x=x[int(edges[i] * SR):int(edges[i + 1] * SR)], lead=(cuts[i - 1][1] - edges[i]) if i else .04, tail=(edges[i + 1] - cuts[i][0]) if i < len(cuts) else .08, take=k) for i in range(len(rows))]
def shorten(p, most):
    """Takes silence out of the middle of any pause inside a line that is longer than `most`."""
    x = p['x']; keep, cur = [], 0
    for a, b in silences(x, min_len=most + .02):
        if a < .1 or b > len(x) / SR - .1: continue
        mid, cut = (a + b) / 2, (b - a - most) / 2
        keep.append(fade(x[cur:int((mid - cut) * SR)])); cur = int((mid + cut) * SR)
    p['x'] = np.concatenate(keep + [x[cur:]])
track, cues, t = [np.zeros(int(LEAD_IN * SR), np.float32)], [], LEAD_IN
for si, s in enumerate(SCRIPT):
    rows = s['rows']; own = {i + 1: r['voice'] for i, r in enumerate(rows) if 'take' not in r}; pieces = [None] * len(rows)
    if own:
        for n, p in zip(own, split(f"{FILM['takes']}-s{s['scene']:02d}", own, s.get('cuts', {}))): pieces[n - 1] = p
    for i, r in enumerate(rows):
        alone = r.get('retake') or r.get('take')
        if alone: pieces[i] = split(alone, {i + 1: r['voice']})[0]
        most = r.get('max_pause', s.get('max_pause'))
        if most: shorten(pieces[i], most)
    gain = {k: 10 ** ((TARGET - lufs(np.concatenate([p['x'] for p in pieces if p['take'] == k]))) / 20) for k in {p['take'] for p in pieces}}
    if si:
        gap = int(s.get('gap_before', SCENE_GAP) * SR); track.append(np.zeros(gap, np.float32)); t += gap / SR
    for i, (r, p) in enumerate(zip(rows, pieces)):
        x = fade(p['x'] * gain[p['take']]); d = len(x) / SR
        cues.append(dict(scene=s['scene'], row=i + 1, start=round(t + p['lead'], 2), end=round(t + d - p['tail'], 2), text=r['voice'], screen=r['screen'], picture=r['picture'], title=s['title'], take=p['take']))
        track.append(x); t += d
        if i < len(rows) - 1 and r['voice'].rstrip()[-1] in '।?!.”':
            extra = int(max(0, r.get('gap_after', MIN_GAP) - p['tail'] - pieces[i + 1]['lead']) * SR); track.append(np.zeros(extra, np.float32)); t += extra / SR
track.append(np.zeros(int(TAIL * SR), np.float32)); y = np.concatenate(track)
y = limit(y * 10 ** ((TARGET - lufs(y)) / 20))
save(at('voice/voice.flac'), y, '-c:a', 'flac', '-sample_fmt', 's16'); json.dump(cues, open(at('voice/cues.json'), 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['scene']:>2}.{c['row']}  {c['start']:7.2f} to {c['end']:7.2f}  {c['text'][:46]}")
print(f'track {len(y) / SR:.2f} s, {lufs(y):.1f} LUFS, times {"from the words" if words else "GUESSED from length (run voice/transcribe.py)"}')
