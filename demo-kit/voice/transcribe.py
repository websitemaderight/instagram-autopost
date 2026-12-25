"""Turns the takes in voice/raw/ back into words with their times, to check the recording and to find where each line ends.
pip install faster-whisper, then: HF_HUB_DISABLE_XET=1 python3 voice/transcribe.py [take ...]
A take that has not changed since it was last read is skipped. It goes take by take on purpose: on one long file the model can skip a stretch."""
import json, glob, os, sys
from common import at, pcm, load, stamp
from faster_whisper import WhisperModel
want = sys.argv[1:]; words = load('voice/words.json', {})
takes = {os.path.splitext(os.path.basename(f))[0]: f for f in sorted(glob.glob(at('voice/raw/*.*')))}
todo = {k: f for k, f in takes.items() if (k in want if want else words.get(k, {}).get('of') != stamp(f))}
model = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=os.cpu_count()) if todo else None
for k, f in todo.items():
    segs, _ = model.transcribe(pcm(f, 16000), language='hi', word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    words[k] = {'of': stamp(f), 'words': [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words]}
    print(k, '|', ' '.join(w[2] for w in words[k]['words']), flush=True)
json.dump(words, open(at('voice/words.json'), 'w'), ensure_ascii=False, indent=1)
