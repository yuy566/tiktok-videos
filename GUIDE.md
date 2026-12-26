# Historias animadas: guía de producción

Público: hispanohablantes de Latinoamérica, mayoría mujeres de 18 a 34 años.

## Hacer un episodio
1. `./setup.sh` (una vez por máquina).
2. Copia `episodes/el-plato-de-mas` a `episodes/<nuevo-slug>`.
3. `tts.py`: lista `L` = (texto, velocidad, pausa, tono). Voz: GIRL (la voz 3 elegida) narra; MOM y LEO para diálogos. Ejecuta `python3 tts.py` dentro del episodio.
4. `scenes.py`: una función por escena, lista `A` = (índice de línea, escena). Dibuja los decorados y personajes nuevos aquí, con las piezas de `engine/draw.py`.
   Revisa también `chunks()` (líneas de diálogo entre comillas), `hour()` (píldora superior) y el flash de `frame()`.
5. `audio.py`: los efectos usan índices de escena; adáptalos.
6. `python3 still.py 0.3` y `0.9`, mira `st.png`: nada cortado, subtítulos sin tapar caras, sin líneas sueltas.
7. `./build.sh <slug>` y revisa fotogramas del mp4 final.

## Estilo fijo
- 1080x1920, 30 fps, 61 a 75 segundos, plano, cabezas grandes, fondo desenfocado, luz cálida o nocturna.
- Subtítulos por grupos de 2 o 3 palabras, blanco, la última en rojo. Píldora arriba. Pantalla final con pregunta de dos opciones.
- Primera frase y primer plano: algo raro y doméstico que se entiende sin contexto.
- Cada episodio se entiende solo. Nunca escribir «final» ni «parte» en el texto de la publicación.
- Personajes originales. Nada de violencia gráfica, sangre, autolesiones, métodos peligrosos imitables, contenido sexual, personas reales, marcas o personajes ajenos.
- Un solo cambio importante por episodio, para saber qué funcionó.

## Personajes
- El plato de más: Luna (pelirroja, vestido amarillo), Leo (rizos, camiseta verde), mamá (moño, delantal).
- La copia eres tú: niña de sudadera azul con estrella y mamá rubia. No se publicó: al dueño de la cuenta no le interesó publicarla. No publicar ese vídeo.
- La mano bajo mi cama: Nina (dos trenzas, pijama menta con nubes), su monstruo (peludo morado, orejas caídas, pulsera de cuentas), la sombra que imita voces, papá (barba).

## Notas técnicas
- YouTube por Windsor (plan actual): 1 subida al día para todo el equipo.
- Las escenas nuevas (camas, puertas, monstruo, manos) están en `episodes/la-mano-bajo-mi-cama/scenes.py`. No reutilizar la misma historia ni recolorear.
