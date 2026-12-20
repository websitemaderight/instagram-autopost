# Short Reels (no voiceover)

Each Reel is one HTML page with `window.setT(t)` that draws the frame at time t (seconds).
`render.js` screenshots it at 30 fps into `fr/`, then:

    node render.js
    ffmpeg -framerate 30 -i fr/%04d.jpg -i sfx.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -shortest -movflags +faststart out.mp4

Sounds (message pops, whooshes, chime) are synthesised with numpy, so there are no licensing issues.
`example-price-please/` is the approved example (Anu, 18 Dec 2026): chat joke, problem screen, solution screen with template-site phone, end card with price and Comment PRICE.

## Config-driven engine (week 1 onward)

`generator/<week>/reels/` (first used in `generator/2026-12-21/reels/`) builds several Reels from one config instead of hand-written HTML:

    python3 reelgen.py reels.json   # writes <id>.html per Reel + meta.json (durations)
    node render.js                  # frames into fr_<id>/ and <id>-cover.jpg
    python3 sfx.py                  # synthesised pops/whooshes/chime -> <id>.wav
    ffmpeg -framerate 30 -i fr_<id>/%04d.jpg -i <id>.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -shortest -movflags +faststart <id>.mp4

Each `reels.json` entry has `id`, `mode` (`chat` or lock-screen notifications), `caption`, `hook_end`, `msgs`, `problem`, `solution`, `sites`, `hook`, `hook_sub`, `cover` (optional `contact`, `date`). Needs `gfl.css`, logos and site screenshots beside it (see `example-price-please/`).

The beats after the hook (problem, site solution, price end card) are built in for the selling short Reel. Set `"kind": "funny"` for a funny (non-selling) Reel: it skips the problem and site screens, holds the punchline for `pause` seconds and ends on logo, "We build websites for small businesses" and the comment hook, with no price. In chat mode a message `[t, "draft", text, seconds]` types and deletes text in the message bar instead of sending a bubble. The signature line sits under the top caption on every frame.
