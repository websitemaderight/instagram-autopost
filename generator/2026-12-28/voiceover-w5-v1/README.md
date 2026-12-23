# w5-v1: See your website before you pay

Voiceover Reel (47.8 s) after sample 8 in `ideas.md`. A phone in a warm room shows a blurred website that becomes clear, while the Google voice (Laomedeia, `voiceovers/audio/w5-v1.mp3`) explains the free homepage preview.

1. `node rec.js` records the websites into `rec/`.
2. `python3 music.py` mixes the voice (as `vo.mp3`), our own music and the effects into `mix.wav`. `tm.py` holds the timing.
3. `python3 render.py` writes the frames to `fr/`, and `python3 render.py cover` writes the cover. It needs `ROOM.jpg` (free Unsplash photo), `logo.png`, `logo_light.png` and `fonts/` (ar, dm, dmb) beside it.
4. Join frames and `mix.wav` with ffmpeg at 30 fps, loudness -15 LUFS.

The photo, fonts and recordings are in the project files, under `instagram/week-2026-12-28/reel-7-see-before-you-pay/source/`.
