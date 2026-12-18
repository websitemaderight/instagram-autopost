# Short Reels (no voiceover)

Each Reel is one HTML page with `window.setT(t)` that draws the frame at time t (seconds).
`render.js` screenshots it at 30 fps into `fr/`, then:

    node render.js
    ffmpeg -framerate 30 -i fr/%04d.jpg -i sfx.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -shortest -movflags +faststart out.mp4

Sounds (message pops, whooshes, chime) are synthesised with numpy, so there are no licensing issues.
`example-price-please/` is the approved example (Anu, 18 Dec 2026): chat joke, problem screen, solution screen with template-site phone, end card with price and Comment PRICE.
