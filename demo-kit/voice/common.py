"""Shared by the voice scripts: reading the script and sound files, and finding pauses."""
import hashlib, json, os, re, subprocess
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
at = lambda *p: os.path.join(ROOT, *p)
def load(name, default=None):
    p = at(name)
    if default is not None and not os.path.exists(p): return default
    return json.load(open(p, encoding='utf-8'))
FILM, SCRIPT = load('film.json'), load('script.json')
take_id = lambda scene: f"{FILM['takes']}-s{scene['scene']:02d}"                                             # the name of a scene's recording
own_rows = lambda scene: {i + 1: r['voice'] for i, r in enumerate(scene['rows']) if 'take' not in r}   # the rows spoken in it, by number
def pcm(f, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def stamp(f):
    """Marks which recording a transcript belongs to, so a new take under the same name is noticed."""
    return hashlib.md5(open(f, 'rb').read()).hexdigest()
def save(f, x, *codec):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', *codec, f], input=x.astype('<f4').tobytes(), check=True)
def lufs(x):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.astype('<f4').tobytes(), capture_output=True).stderr.decode()
    return float(out[out.rfind('Summary:'):].split('I:')[1].split('LUFS')[0])
def fade(x, n=int(SR * .008)):
    x = x.copy(); r = np.linspace(0, 1, n, dtype=np.float32); x[:n] *= r; x[-n:] *= r[::-1]; return x
def limit(x, ceil=.84):
    k = int(SR * .004); a = np.abs(x)
    env = np.array([a[max(0, i - k):i + k].max() for i in range(0, len(a), k // 2)]); env = np.interp(np.arange(len(a)), np.arange(len(env)) * (k // 2), env)
    g = np.convolve(np.minimum(1, ceil / np.maximum(env, 1e-6)), np.ones(k) / k, 'same'); return (x * np.minimum(g, 1)).astype(np.float32)
def silences(x, thr_db=-38, min_len=.07):
    """Quiet stretches as [(start, end)] in seconds."""
    hop, win = int(SR * .005), int(SR * .02); n = (len(x) - win) // hop
    c = np.concatenate([[0], np.cumsum(x.astype(np.float64) ** 2)]); i = np.arange(n) * hop
    quiet = 10 * np.log10((c[i + win] - c[i]) / win + 1e-12) < thr_db
    edges = np.flatnonzero(np.diff(np.concatenate([[0], quiet.astype(int), [0]])))
    return [(a * hop / SR, ((b - 1) * hop + win) / SR) for a, b in zip(edges[::2], edges[1::2]) if ((b - 1 - a) * hop + win) / SR >= min_len]
letters = lambda s: re.sub(r'[\s।,?!“”"\-.…:;]', '', re.sub(r'\[pause[^\]]*\]', '', s))
