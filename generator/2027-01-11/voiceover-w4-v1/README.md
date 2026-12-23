# w4-v1: A jewellery website we built, explained by voice

Voiceover Reel (38.5 s) after sample 7 in `ideas.md`. One laptop in a dark room scrolls Aurelle while the Google voice (Zephyr, `voiceovers/audio/w2-v6.mp3`) explains it.

1. `node rec.js` records the website frame by frame into `rec/` (home page, the kundan set and its enquiry form, more of the home page).
2. `python3 music.py` writes the quiet music bed, `music.wav`.
3. `python3 render.py` writes the frames to `fr/`. It needs `A.jpg` (the laptop photo, free Unsplash licence), `logo.png` and `fonts/` (archivo, dm, dmb, is0) beside it.
4. Join with ffmpeg: the voice starts 0.6 s in, at about -16 LUFS, with the music at 0.13 volume under it.

The photo, fonts and recordings are in the project files, under `instagram/week-2026-12-28/reel-6-jewellery-voiceover/source/`.
