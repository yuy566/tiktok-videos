#!/usr/bin/env bash
# ./privado.sh abrir | cerrar   (requiere KIT_KEY). El motor y las fuentes van cifrados.
set -eo pipefail; cd "$(dirname "$0")"; : "${KIT_KEY:?falta KIT_KEY}"; export KIT_KEY; mkdir -p cifrado privado/episodios
C="openssl enc -aes-256-cbc -pbkdf2 -iter 300000 -pass env:KIT_KEY"
case "$1" in
 abrir) for f in cifrado/*.enc; do $C -d -in "$f" | tar xz -C privado; done; ls privado privado/episodios;;
 cerrar) X="--exclude=.venv --exclude=models --exclude=__pycache__ --exclude=*.mp4 --exclude=*.jpg --exclude=*.png --exclude=*.log --exclude=*.wav"
  if [ "$2" = kit ]; then tar cz --exclude=.venv --exclude=models --exclude=__pycache__ --exclude=*.mp4 -C privado kit | $C -out cifrado/kit.enc; fi
  if [ "$2" = kit2 ]; then tar cz --exclude=.venv --exclude=modelos --exclude=__pycache__ --exclude=*.mp4 --exclude=*.log --exclude=*.jpg -C privado kit2 | $C -out cifrado/kit2.enc; fi
  for d in privado/episodios/*/; do [ -d "$d" ] || continue; s=$(basename "$d"); [ -f "cifrado/ep-$s.enc" ] && [ "$2" != todo ] && continue
   tar cz $X --exclude=refs -C privado "episodios/$s" | $C -out "cifrado/ep-$s.enc"; done; ls -la cifrado;;
 *) echo "abrir | cerrar [kit|kit2|todo]"; exit 1;; esac
