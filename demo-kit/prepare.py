"""Collects film.json, the voice times and the notes beside every still into stage/data.js. Run after changing any of them."""
import glob, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
read = lambda f: json.load(open(f, encoding='utf-8'))
cues = read('voice/cues.json'); meta = {}
for f in sorted(glob.glob('stage/stills/*.json')):
    m = read(f); m['offset'] = 0 if m.get('full') else m.get('scrollY', 0); meta[os.path.basename(f)[:-5]] = m
dump = lambda x: json.dumps(x, ensure_ascii=False).replace('</', '<\\/')
with open('stage/data.js', 'w', encoding='utf-8') as out:
    out.write(f"window.FILM = {dump(read('film.json'))};\nwindow.CUES = {dump([{k: c[k] for k in ('scene', 'row', 'start', 'end')} for c in cues])};\nwindow.STILL_META = {dump(meta)};\n")
print(len(meta), 'stills,', len(cues), 'lines')
