#!/bin/bash
# Motor nuevo (desde el 27 dic 2026): abre lo cifrado e instala kit2. Requiere KIT_KEY.
set -e; cd "$(dirname "$0")"
./privado.sh abrir >/dev/null
cd privado/kit2 && ./install.sh
echo "Leer privado/kit2/GUIA.md"
