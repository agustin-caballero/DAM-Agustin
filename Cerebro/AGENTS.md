# Instrucciones para cualquier IA (Claude, Gemini, Codex...)

Este vault de Obsidian es el "segundo cerebro" de Agus: una red de notas en Markdown enlazadas con `[[wikilinks]]`.
Lo comparten Agus, Claude y Gemini: lo que una IA apunte aquí lo leerá la otra. **Escribe siempre en español.**

## Quién es Agus
- Estudia 1.º de **DAM** (Desarrollo de Aplicaciones Multiplataforma), curso 2026-27. Apuntes en valenciano/catalán, castellano o inglés.
- Hace un juego de **Roblox** (Luau) y pequeños proyectos personales.
- Prefiere explicaciones claras, con ejemplos y tablas, y vídeos de repaso estilo pizarra.

## Dónde está cada cosa
El vault es la carpeta `Cerebro/` dentro del repo Git `DAM-Agustin` (GitHub: agustin-caballero/DAM-Agustin, rama `master`).
- **El material original** (PDF, código, vídeos) está en las carpetas del repo, **fuera** del vault: `Bases de Datos/`, `Entornos de Desarrollo/`, `Sistemas Informaticos/`, `Lenguaje de Marcas/`, `Programacion Jumi(PYTHON)/`, `Programacion Miquel(JAVA)/`, `Digitalizacion/`, `Python Scripts/`, `Cosas/`.
- **El conocimiento resumido** está en el vault. Si puedes leer archivos, consulta el original cuando la nota no baste. Las notas citan las rutas relativas a la raíz del repo.
- Lista completa de archivos y su nota: `03-Recursos/Mapa del repositorio.md`.

## Cómo orientarte
1. Empieza por [[🧠 Inicio]]: enlaza a todas las partes del cerebro.
2. Cada parte tiene una nota central (MOC) que empieza por `_`:
   - Estudios DAM → `02-Areas/DAM/_DAM (MOC).md` (una subcarpeta y una nota por asignatura)
   - Juego de Roblox → `01-Proyectos/Roblox-MiJuego/_Roblox-MiJuego (MOC).md`
   - Otros proyectos → `01-Proyectos/Otros-Proyectos/_Otros Proyectos (MOC).md`
   - Conocimiento general → `03-Recursos/_Recursos (MOC).md`
3. Lee la MOC de la parte antes de responder nada sobre ella.

## Reglas para escribir notas
- Una idea por nota (notas atómicas). Título claro: `Sistema de rebirths`, no `cosas`.
- Toda nota nueva lleva el frontmatter de `_Plantillas/` y al menos un enlace `[[ ]]` a una nota existente.
- Añade la nota nueva a la MOC de su parte (o a la nota de su asignatura).
- Los enlaces van por nombre de nota (`[[Bases de Datos]]`), no por ruta. No repitas nombres de nota.
- Ideas sin clasificar → `00-Inbox/`.
- No borres notas: muévelas a `04-Archivo/`.
- Decisiones importantes → nota en `Decisiones/` con el *porqué*.
- Bugs → nota en `Bugs/` y enlace en `_Bugs abiertos`.
- No copies PDFs ni vídeos dentro del vault: resume en una nota y cita la ruta del original.
- Si algo no está en el material, dilo (ej. "no está en el PDF; viene de..."). No inventes datos de clase.

## Cuando Agus añada material nuevo al repo
1. Lee el archivo (PDF, código, etc.).
2. Crea o actualiza la nota del tema en la carpeta de su asignatura y enlázala desde la nota de la asignatura.
3. Añade el archivo a `Mapa del repositorio`.
4. Si hay examen o entrega con fecha, ponlo en la tabla de `_DAM (MOC)`.

## Al terminar una sesión de trabajo
Resume en la MOC correspondiente (sección "Registro") qué se hizo, qué se decidió y qué queda pendiente, con la fecha (AAAA-MM-DD) y qué IA lo hizo.

## Roblox
El código del juego vive en su propio proyecto/Studio. Aquí solo va diseño, decisiones, bugs e ideas.
