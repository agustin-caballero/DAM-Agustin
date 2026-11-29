# Cómo pedirle a otro chat un vídeo de repaso en estilo pizarra

> **Lo más fácil:** en cualquier chat nuevo de Claude Code en este ordenador, escribe `/video-pizarra` y adjunta o indica tus apuntes. El comando ya está instalado, con el mismo motor que el vídeo v2.

Si es otro chat sin acceso a tus archivos (por ejemplo claude.ai en el navegador), copia el texto de abajo y pégalo junto con tus apuntes.

---

## Texto para pegar

Hazme un vídeo de repaso para un examen a partir de estos apuntes. Quiero un vídeo **en estilo pizarra blanca animada (whiteboard animation)**, NO diapositivas con texto.

**Estilo visual (obligatorio):**
- Fondo blanco. Dibujos a línea negra con un ligero temblor de mano y algún relleno de color suave (azul, verde, naranja, rojo).
- Cada dibujo **se va trazando solo mientras la voz lo explica**, con una **mano con rotulador** que sigue la punta. Los textos se "escriben" y los rellenos se colorean con la mano.
- **Sincronía por palabra:** cada dibujo empieza justo cuando la voz nombra ese concepto. Por ejemplo, la caja "ALU" aparece al decir "ALU". Usa las marcas de tiempo por palabra del sintetizador de voz.
- Letra manuscrita (en Windows sirve la fuente "Ink Free").
- **Muy poco texto en pantalla**: etiquetas de 2 a 5 palabras. La explicación la da la voz.
- **Una idea por escena**, con dibujos que representen el concepto. Por ejemplo:
  - Un libro que entra en una máquina con engranajes para "compilador".
  - Escalones para el modelo en cascada y una espiral para el modelo en espiral.
  - Muñecos con objetos para los roles.
  - Una línea de código con flechas a sus partes para los elementos de un lenguaje.
- Entre escena y escena, la pizarra se desplaza hacia un lado. Subtítulos abajo y el nombre del capítulo en una esquina.

**Narración:**
- Voz en español (por ejemplo, edge-tts con `es-ES-AlvaroNeural` a +10 %), tono cercano, con analogías y ejemplos.
- Que cubra **todo** el temario en unos 15-20 minutos, sin enrollarse.
- Si los apuntes están en otro idioma (por ejemplo, valenciano), pon entre paréntesis los términos originales clave.
- Al final, una "chuleta" con las trampas típicas de examen.

**Calidad (si puedes ejecutar código):**
- Python + pycairo para dibujar cada fotograma (1920x1080, 30 fps), edge-tts para la voz e imageio-ffmpeg para montar el MP4.
- Antes de renderizar, revisa automáticamente que ningún texto se solape ni se salga, y genera una imagen fija de cada escena para revisarla a ojo.
- Antes del vídeo completo, enséñame una muestra de unos 30 segundos.
- Genera también una copia en 720p de menos de 29 MB para verla en el móvil, con capítulos.

---

## Si usas el kit a mano (Claude Code en este PC)

Archivos de esta carpeta:
- `whiteboard2.py`: el motor (sincronía por palabra, mano, coloreado, subtítulos, capítulos, revisión de solapes, copia móvil).
- `lib2.py`: unos 60 dibujos reutilizables.
- `ejemplo_v2.py`: el guion completo del vídeo v2 de Entornos de Desarrollo, como ejemplo.

Necesita: `pip install pycairo edge-tts imageio-ffmpeg`.

- Imágenes fijas y revisión de solapes: `python ejemplo_v2.py preview`
- Clip de prueba de las escenas 3 y 4: `python ejemplo_v2.py clip 3 5 prueba.mp4`
- Vídeo y copia para el móvil: `python ejemplo_v2.py "video.mp4" "movil.mp4"`
