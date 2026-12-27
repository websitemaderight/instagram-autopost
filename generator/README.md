# generator

Source for every post and Reel. The final files that get published live in `docs/media/`; this folder is what rebuilds them.

## Layout

- `gen.py`, `brand/`, `fonts/`, `img/`, `shots/`: shared tools. `gen.py` holds the image templates; `shots/` holds phone-width screenshots of the template sites.
- `reels/`: how short Reels are built (`README.md`) and the approved first example.
- One folder per batch, named by the date of its first day (a week's folder is its Monday):
  - `2026-12-18-launch/`: the five launch posts (w0-01 to w0-05).
  - `2026-12-21/`: week 1, 21 to 27 Dec 2026 (w1-*), approved 20 Dec.
  - `2026-12-28/`: Reels made for the week of 28 Dec 2026. So far `voiceover-w5-v1/`, the free preview voiceover Reel, approved 23 Dec and queued for 26 Dec.
  - `2027-01-11/`: week of 11 Jan 2027. So far `voiceover-w4-v1/`, the jewellery website voiceover Reel, approved 23 Dec, then dropped by Anu on 27 Dec. It never posted.

Only approved batches are kept here. Earlier drafts are in git history.

## Inside a week folder

- `posts.py`: the feed posts (slides, captions, notes). Run it to write `posts.json`, then from `generator/` run `python3 gen.py <week>/posts.json` to render the images.
- `captions.json`: the final short captions, by post id (`[instagram, facebook]`). These win over the captions in `posts.py`.
- `reels/`: short Reels (`reels.json` config, `reelgen.py`, `sfx.py`, `render.js`). See `../reels/README.md`.
- `voiceover_scripts.json`: voiceover Reel scripts, shots and on-screen captions.
- `voiceover/`: voiceover Reel video source (`vo.json` timeline, `vogen.py`, screenshots). Audio comes from `voiceovers/audio/<id>.mp3`.

Ids: `w<week>-NN` feed posts, `w<week>-rN` short Reels, `w<week>-vN` voiceover Reels.
