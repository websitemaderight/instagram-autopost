"""Writes the recording request for the "Make voiceovers" workflow in websitemaderight/instagram-autopost: one take per scene.
python3 voice/request.py > <repo>/voiceovers/requests/<film>.json
Rows with "take" are left out (they use a ready recording). Give a scene "markup" in script.json to shape its pauses."""
import json, sys
from common import FILM, SCRIPT, own_rows, take_id
out = []
for s in SCRIPT:
    words = ' '.join(own_rows(s).values())
    if words: out.append({'id': take_id(s), 'voice': FILM['voice'], **({'markup': s['markup']} if 'markup' in s else {'text': words})})
json.dump(out, sys.stdout, ensure_ascii=False, indent=1); print()
n = sum(len(r.get('text') or r['markup']) for r in out)
print(f'{len(out)} takes, {n} characters, about {n / 16:.0f} s of speech', file=sys.stderr)
