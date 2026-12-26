#!/bin/bash
# Abre el motor cifrado e instala la voz y las librerías. Requiere KIT_KEY.
set -e; cd "$(dirname "$0")"
./privado.sh abrir
cd privado/kit; ./install.sh; source .venv/bin/activate
[ -d models/cbv3 ] || python setup_models.py
fc-list | grep -qi 'Montserrat' || echo 'AVISO: falta la fuente Montserrat'
echo OK
