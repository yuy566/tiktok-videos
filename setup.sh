#!/bin/bash
# Prepara el entorno: librerias, voz Kokoro (npm) y fuentes
set -e; cd "$(dirname "$0")"; mkdir -p .cache ~/.fonts
pip install --break-system-packages -q cairocffi opencv-python-headless numpy kokoro-onnx soundfile onnxruntime 2>&1 | grep -i error || true
cp engine/fonts/*.ttf ~/.fonts/; fc-cache -f
cd .cache
[ -d kokoro-js ] || { npm pack kokoro-js@1.2.1 >/dev/null 2>&1; mkdir -p kokoro-js; tar xzf kokoro-js-1.2.1.tgz -C kokoro-js; }
[ -f kokoro.onnx ] || { npm pack kokoro-q8-shards@1.0.0 >/dev/null 2>&1; mkdir -p shards; tar xzf kokoro-q8-shards-1.0.0.tgz -C shards; cat shards/package/kokoro-q8.part*.bin > kokoro.onnx; }
echo "fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478  kokoro.onnx" | sha256sum -c
python3 - <<'P'
import numpy as np
d='kokoro-js/package/voices'
np.savez('voices.npz',**{n:np.fromfile(f'{d}/{n}.bin',dtype=np.float32).reshape(-1,1,256) for n in('ef_dora','em_alex')})
P
echo OK
