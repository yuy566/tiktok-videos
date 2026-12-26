# Shorts de animales graciosos (nuevo canal de YouTube)

Recipe for 2 funny Spanish animal shorts per day. Footage: only free-license clips from Pexels.

## Setup (fresh workspace)
```
pip install --break-system-packages -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install --break-system-packages -q chatterbox-tts faster-whisper
```
Needs allowed hosts: www.pexels.com, videos.pexels.com, huggingface.co (+ *.hf.co).

## Work folder
```
mkdir -p ~/work && cd ~/work && cp <repo>/animales/{build.py,tts.py} . && mkdir -p clips
```

## 1. Clips
- Search Pexels in the browser: `https://www.pexels.com/search/videos/<query>/?orientation=portrait`
  (queries: funny dog, funny cat, hamster, puppy, kitten, parrot, rabbit, goat, duck, pig, guinea pig...).
  Take ids from links `/download/video/<ID>/`. If no browser works, use ids from `reserva.txt`.
- Never reuse ids from `usados.txt`.
- Download: `url=$(curl -s -o /dev/null -w '%{redirect_url}' -A "Mozilla/5.0" "https://www.pexels.com/download/video/$ID/?h=1920&w=1080")`
  then `curl -sL -o clips/$ID.mp4 "$url"` (if url is uhd, try replacing `uhd_W_H` with `hd_1080_1920`).
- Make a contact sheet (3 frames per clip) and LOOK at it before writing jokes. Jokes must match what is on screen.

## 2. shorts.json
Same format as `ejemplo_shorts.json`: per short a `title` (hook with emoji) and 5-6 `scenes`
`{clip, start (sec), text}`. One short line per scene, natural Latin American Spanish (Peru-friendly: "caño", "carro"),
funny narrator voice, hook in the first line, last line = question for comments. Total 17-25 s.

## 3. Voice
`python3 tts.py` (Chatterbox Multilingual, built-in female voice, language es, exaggeration 0.75, cfg 0.45, temp 0.8).
~20 s per line on CPU; run in background and wait.

## 4. Build
`python3 build.py` -> `out/<name>.mp4` 1080x1920, word-by-word captions (active word yellow), hook title 3 s.
build.py uses whisper "small" to trim babble after the last word and to time captions.

## 5. Check (mandatory)
- Transcribe each final mp4 with faster-whisper small: every line must match the script (minor whisper typos ok).
  A line with babble, missing words or wrong words: delete `audio/<name>_<i>.wav` and its `_trim.wav`, rerun tts.py + build.py.
- Look at 6 stills per video: captions readable, not over faces, no black bars.
- Content: no injuries, no animal suffering, no real people's faces as the joke, no brands.

## 6. Bookkeeping
Append used ids to `usados.txt`, remove them from `reserva.txt`, add one line per short to `historial.md`
(date, name, title, clip ids). Commit and push to main (no mp4 files in this folder).
