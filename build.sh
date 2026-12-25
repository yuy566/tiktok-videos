#!/bin/bash
# Uso: ./build.sh <episodio>   -> videos/<episodio>.mp4 (1080x1920, 30 fps, con sonido)
set -e; R="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$R/videos"; cd "$R/episodes/$1"
python3 audio.py; rm -f seg*.mp4
N=$(python3 -c "import json;print(int(json.load(open('vo/t.json'))['total']*30))"); M=$((N/2))
python3 "$R/engine/render.py" 0 $M & p=$!; python3 "$R/engine/render.py" $M $N; wait $p
printf "file seg0.mp4\nfile seg$M.mp4\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart "$R/videos/$1.mp4"
rm -f seg*.mp4 l.txt; ffprobe -v error -show_entries format=duration,size -of compact "$R/videos/$1.mp4"
