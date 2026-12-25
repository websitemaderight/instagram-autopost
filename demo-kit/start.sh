#!/bin/bash
# Sets up a new film: ./start.sh /path/to/new/folder   (copies the kit and the logos there, and installs the two fonts)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; TO="${1:?give the folder for the new film}"
[ -e "$TO/film.json" ] && { echo "$TO already holds a film"; exit 1; }
mkdir -p "$TO"; cp -r "$HERE"/. "$TO"/
cp "$HERE"/../generator/brand/horizontal.svg "$HERE"/../generator/brand/horizontal-dark.svg "$TO"/stage/
mkdir -p "$TO"/stage/stills "$TO"/stage/photos "$TO"/voice/raw
cd "$TO" && npm install --silent --no-audit --no-fund
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow
echo "ready: $TO"
