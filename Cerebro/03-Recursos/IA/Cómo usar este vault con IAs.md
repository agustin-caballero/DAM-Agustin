---
tipo: recurso
tags: [ia]
---
# Cómo usar este vault con IAs
Parte de [[_Recursos (MOC)]]. Las reglas están en [[AGENTS]].

## Cómo está montado
- Las instrucciones viven en **un solo archivo**: `Cerebro/AGENTS.md`. Los demás solo lo importan, así no hay que mantener tres copias.
- `CLAUDE.md` y `GEMINI.md` usan `@AGENTS.md`: Claude Code y Gemini CLI cargan el contenido de verdad (un `[[wikilink]]` solo no lo cargan).
- También hay `CLAUDE.md`, `GEMINI.md` y `AGENTS.md` en la **raíz del repo** (`DAM-Agustin/`), que importan `Cerebro/AGENTS.md`. Así da igual si abres la IA en el repo o en el vault.

| IA | Cómo |
|---|---|
| Claude Code (terminal o app de escritorio) | Abre `DAM-Agustin` o `DAM-Agustin/Cerebro`. Lee `CLAUDE.md` solo |
| Gemini CLI | Ejecuta `gemini` dentro de `DAM-Agustin` o `Cerebro`. Lee `GEMINI.md` solo |
| Codex / Cursor / Copilot | Leen `AGENTS.md` en la raíz |
| Claude Desktop (MCP) | Plugin *Local REST API* + servidor MCP de Obsidian |
| Dentro de Obsidian | Plugins *Copilot* (varios proveedores) y *Smart Connections* (búsqueda por significado) |
| ChatGPT / Gemini web / Claude web | El repo ya está en GitHub (`agustin-caballero/DAM-Agustin`): conéctalo, o sube las notas a un Proyecto/Gem |

## Mantenerlo al día
- Material nuevo en el repo → *"Añade al cerebro lo nuevo de [carpeta] según AGENTS.md"*.
- El plugin **Obsidian Git** puede hacer commit y push solo cada X minutos.

Prompts para empezar: [[Prompts útiles]].
