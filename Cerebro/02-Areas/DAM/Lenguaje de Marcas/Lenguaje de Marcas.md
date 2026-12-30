---
tipo: asignatura
area: dam
tags: [dam, marcas, html, css]
---
# 🌐 Lenguaje de Marcas
Parte de [[_DAM (MOC)]]. Módulo M04 (Llenguatges de Marques).

**Material en el repo:** `Lenguaje de Marcas/` (prácticas de HTML y CSS; enunciados en catalán).

## 1.er examen (2026-12-02)
Carpeta: `Lenguaje de Marcas/1ER EXAMEN ME VOY A MORIR/` con 8 PDFs: `UT1 Els llenguatges de marques.pdf`, `Markdown.pdf`, `UT2 HTML I.pdf`, `UT2 HTML II.pdf`, `UT2 HTML III.pdf`, `UT3 CSS.pdf`, `UT3 CSS II.pdf`, `UT3 CSS III.pdf`.

**Resumen completo con diagramas:** `Lenguaje de Marcas/1ER EXAMEN ME VOY A MORIR/Resumen examen Lenguaje de Marcas.html` (también publicado en https://claude.ai/artifact/LDeRRyMyd6GAyyGmvWDUn8).

| PDF | Temas |
|---|---|
| UT1 | Qué es una marca, agente de usuario, GML → SGML (metalenguaje, DTD) → HTML/XML, 5 características, clasificación (presentación, descriptivo, híbrido), W3C |
| Markdown | Gruber y Swartz 2004; sintaxis (salto de línea = 2 espacios) |
| HTML I | Versiones (IETF 2.0 → W3C 3.2 → HTML5 2014), anatomía de un elemento, `head`: title, base, meta name / http-equiv, Open Graph, link, script, style |
| HTML II | Bloque vs línea, texto, listas (ul/ol/dl), 3 tipos de enlace, div/span, img y map, tablas, iframe, object |
| HTML III | Formularios (form, input y atributos, button, select, textarea, label for=id, fieldset), video/audio/source/canvas, etiquetas semánticas |
| CSS | Regla CSS, reglas @, 3 ubicaciones y prioridad, id/class, selectores, combinadores, atributos, pseudoclases y pseudoelementos |
| CSS II | display, modelo de cajas, overflow, position (static, relative, absolute, fixed, sticky), float/clear/z-index, cascada y herencia |
| CSS III | Responsive: media queries, breakpoints, viewport, Flexbox, box-sizing, em/rem/vw/vh, imágenes adaptables (max-width, srcset) |

Erratas de los PDFs: `font-color` no existe (es `color`); `:required` selecciona los que **sí** tienen required.

## Prácticas
| Carpeta | Práctica | Qué se trabaja |
|---|---|---|
| `T2-1-HTML/esem.html` | "Primera Pàgina WEB" (14/10/2026): página sobre tu película favorita con header, nav, article, footer y una tabla de nominaciones | Estructura HTML semántica, `<meta>`, tablas, CSS interno con `float` |
| `T2-1-HTML/formulari.html` | Formulario de matrícula | `<form>`, `<fieldset>`/`<legend>`, `<label for>`, inputs `text`, `email`, `password`, `date`, `number` (min/max), `radio`, `checkbox`, `<select>`, `required` |
| `T2-4-CSS/` (`index.html` + `style.css`) | "Primera Pàgina amb CSS" | CSS externo; selectores de etiqueta, `#id` y `.clase`; `:hover`; tarjetas con `border-radius` |
| `T2-5/` (`index.html` + `estils.css`) | "Selectors, Cascada i Box Model" | Las 3 ubicaciones del CSS y su prioridad; selectores avanzados; `box-sizing: border-box` |
| `T2-6/dashboard.html` + `layout.css` | "Flexbox, Grid i Responsive": panel DAM | `display: grid` con `grid-template-areas`, `repeat(3, 1fr)`; Flexbox para cabecera y tarjetas |
| `T2-6/bootstrap.html` | El mismo panel con Bootstrap 5.3 | `container`, `row`, `col-12 col-md-6 col-lg-4`, `card`, `navbar`, `btn` |

## Lo que hay que saber
- **Cascada CSS:** prioridad **en línea (`style=""`) > interno (`<style>`) > externo (`.css`)**. Un `!important` en el externo gana a todo (lo explica el comentario de `estils.css`). A igual ubicación, gana la regla más **específica** (id > clase > etiqueta) y, si empatan, la última.
- **Box model:** contenido + padding + border + margin. Con `box-sizing: border-box` el padding y el borde no aumentan el ancho.
- **Flexbox** (una dimensión): `justify-content`, `align-items`, `gap`, `flex-direction`.
- **Grid** (dos dimensiones): `grid-template-columns`, `grid-template-areas`, `grid-area`.
- **Responsive:** media queries, o las columnas de Bootstrap (`col-md-6`...).

## Fallo encontrado
En `formulari.html` la casilla `id="P"` (Programación) tiene la etiqueta "Lenguaje de Marcas" repetida.
