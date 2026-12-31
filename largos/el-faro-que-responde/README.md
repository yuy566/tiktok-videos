# El faro que responde (YouTube, 16:9, ~10:30)
Motor propio en skia (dibujo vectorial por código). Voz: Nestor - Energetic & Funny Storyteller (Eleven v4).
1. `pip install skia-python numpy scipy soundfile opencv-python-headless` + `apt install libegl1 libgl1 libgles2`
2. `python3 tts.py` (gasta créditos; las voces ya están en `vo/`) y `python3 audio_t.py` (tiempos por palabra)
3. `python3 hoja.py DIR` (un fotograma por plano) · `seq 0 11 | xargs -P4 -I{} python3 render.py {} 12 DIR`
4. `python3 sonido.py mezcla.wav` · `python3 extras.py` (portada, subtítulos, descripción)

`arte.py` = decorados y personajes · `planos.py` = 203 planos ligados a las palabras.
Luz del sur (la pista para comentarios): 0:43, 3:40 y 8:00.
