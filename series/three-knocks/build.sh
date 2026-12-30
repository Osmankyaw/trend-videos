#!/bin/bash
# Builds the whole season: voices and mix, frames, final files. Needs ../../setup.sh once. Usage: build.sh [episodes]
set -e
cd "$(dirname "$0")"; PY=../../.venv/bin/python; EPS=${*:-1 2 3 4 5 6}; M=4
echo $EPS | tr ' ' '\n' | xargs -P4 -I{} $PY audio.py {}
for e in $EPS; do for k in $(seq 0 $((M-1))); do echo "$e $k"; done; done | xargs -P4 -L1 sh -c 'node render.js video $0 $1 '$M' .work/v$0-$1.mp4'
for e in $EPS; do
 for k in $(seq 0 $((M-1))); do echo "file 'v$e-$k.mp4'"; done > .work/l$e.txt
 ffmpeg -y -loglevel error -f concat -safe 0 -i .work/l$e.txt -i .work/ep$e.wav -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 160k -shortest -movflags +faststart episode-$e.mp4 &
done; wait
