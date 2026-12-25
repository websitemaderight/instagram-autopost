#!/bin/bash
# Renders and joins the film: ./build.sh wide|tall [scene ...]   With scene numbers, only those are rendered again.
set -e; cd "$(dirname "$0")"; SHAPE="${1:?wide or tall}"; shift || true
python3 prepare.py; node events.js "$SHAPE"; python3 sound/make_sound.py "$SHAPE"
ALL=$(python3 -c "import json;print(*dict.fromkeys(c['scene'] for c in json.load(open('voice/cues.json'))))")
echo ${@:-$ALL} | tr ' ' '\n' | xargs -P 3 -I{} node render.js "$SHAPE" {}
mkdir -p out; : > "segments/$SHAPE.txt"; for n in $ALL; do echo "file '$SHAPE-$(printf %02d "$n").mp4'" >> "segments/$SHAPE.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "segments/$SHAPE.txt" -i "sound/mix-$SHAPE.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "out/$SHAPE.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "out/$SHAPE.mp4"
