# Demo film kit

Builds a voiceover demo film of a website we made, in landscape (`wide`, 1920x1080) and portrait (`tall`, 1080x1920) from one set of scenes. Landscape is for the full film, portrait for the short videos made from it.
It came out of the clothing store demo (December 2026). How to plan, write and direct a film is in Anu's `demo-video-creator` skill; this page is only how the tools work.

The idea: the approved voice sets every time in the film. Screens are sharp stills of the real website, animated in one HTML page that draws the frame at any moment `t`. So one scene can change without touching the rest, and the same time always gives the same picture.

## Files

| File | What it is |
| --- | --- |
| `film.json` | The website: name, address, voice, photos for the opening, `colours` (its main colour and the lettering on it, for drawn emails and messages), `customer` (the label for their screen, such as "Your patient"), `start_sound` (what marks the start of the story after the opening: `door` is a shop-door bell, `""` is none), `hide` (selectors of pop-ups to keep off camera), `stops` (the progress line, such as `[[1, "7:30 AM"], [3, "10 AM"]]`), and `music` (which mood starts at which scene, see `sound/make_sound.py`) |
| `script.json` | The approved script: scenes, each with rows of `voice`, `picture`, `screen` |
| `capture/lib.js`, `capture/example.js` | Films stills with Playwright: `snap()` saves the picture, the bars that stay put, and where named buttons sit |
| `voice/` | `request.py` writes the recording request, `transcribe.py` turns takes back into words, `join.py` makes the voice track and its times |
| `stage/engine.js` | Devices, camera, taps, rings, captions, scenes. `stage/film.js` holds the layout, our tagline and contacts, and the shots every film shares. `stage/mocks.js` has the lock screen, inbox, email and chat |
| `stage/scenes.js` | The scenes of this film. The starter has four |
| `sound/make_sound.py` | Our own music and effects made in code, and the final mix |
| `look.js`, `sheet.py`, `board.js` | Test frames, a contact sheet, the storyboard page |
| `page.js` | Opens the film page; used by the four scripts below |
| `build.sh` | Renders and joins the film |
| `brand/tagline-iapetus.flac` | The tagline reading from the first film, in the old Google voice Iapetus. New films use ElevenLabs voices, so record the tagline again in the film's own voice |
| `examples/drape-room/` | The finished clothing store film: its script and all its scenes, to borrow shots from. It was written before the kit, so its scene 0 sits at negative times and it carries its own copy of the layout; its stills are not kept. It has no scene 2: the store's introduction moved into the opening |

## Making a film

    demo-kit/start.sh /tmp/film && cd /tmp/film          # needs Node, Playwright, Python 3 and ffmpeg
    # 1. fill in film.json and script.json
    python3 voice/request.py > lines.json                 # each scene's words; record them on the ElevenLabs website (always ElevenLabs, never the Google workflow)
    # 2. put the recordings in voice/raw/ (<takes>-s01.mp3 and so on)
    pip install faster-whisper && HF_HUB_DISABLE_XET=1 python3 voice/transcribe.py
    python3 voice/join.py                                 # voice/voice.flac and voice/cues.json
    # 3. film the stills into stage/stills/, put the opening's photos in stage/photos/
    FILM_URL=http://127.0.0.1:4321 node capture/scene1.js
    # 4. write stage/scenes.js, looking as you go
    python3 prepare.py && node look.js wide 1.5,6,9 && python3 sheet.py sheet.jpg 3 frames/wide-*.jpg
    node board.js                                         # storyboard: board/index.html
    # 5. render: about 12 frames a second per scene, three scenes at a time
    ./build.sh wide                                       # out/wide.mp4 (tall for a short portrait video: out/tall.mp4)
    ./build.sh wide 3                                     # after a change to scene 3 only (scene 4 is rendered too, as it opens on the end of 3)

Keep the film's own folder somewhere that lasts (project files or a repo). The kit's `.gitignore` leaves out everything that can be made again, except that recordings and stills are slow to remake, so save those too.

## Voice details

- One take per scene, named `<takes>-sNN`. `join.py` finds the pause between two lines from the words, or guesses from their length when there is no transcript.
- A cut in the wrong place: set `"cuts": {"2": [5.83, 6.05]}` on the scene (the pause after row 2, in seconds of that take).
- A retake of one line: record it under a new id and put `"retake": "<id>"` on that row. Rows that were never part of the scene's take use `"take"`, as the tagline does with `"take": "tagline"`.
- `"max_pause": 0.75` on a scene or row shortens longer pauses inside its lines. `"gap_before": 2.0` on a scene sets the pause before it, `"gap_after"` on a row the pause after it.
- Nothing after a scene moves when only that scene's pictures change. A change to the voice moves every later scene, so render them all again.
