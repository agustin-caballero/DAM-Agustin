---
tipo: apunte
area: dam
tags: [dam, entornos]
---
# IDE: VS Code e IntelliJ
Parte de [[Entornos de Desarrollo]] (UT2). Fuente: `Entorns Integrats de Desenvolupament.pptx` y el resumen.

**IDE** (Integrated Development Environment): programa que reúne herramientas para desarrollar. Mínimo: **editor, compilador/intérprete, depurador**. Además: autocompletado, resaltado de sintaxis, terminal, [[Git]], snippets, personalización.

## IDEs del curso
| IDE | Licencia | Uso en clase |
|---|---|---|
| VS Code | Código abierto (MIT); VSCodium es la variante 100 % libre | Python |
| IntelliJ IDEA | Community libre + Ultimate de pago (gratis con JetBrains Student Pack) | Java |
| Eclipse / NetBeans | Libres | Alternativas para Java |
| Visual Studio | Propietario (Community gratis) | C# / .NET |

## VS Code vs IntelliJ
- **VS Code:** editor ligero y modular; lenguajes por extensiones; usa compiladores e intérpretes **externos**; menos recursos.
- **IntelliJ:** IDE completo (sobre todo Java); análisis estático y refactorización avanzados; Maven, Gradle, Spring; trae compilador y depurador.
- **Análisis estático:** revisa el código sin ejecutarlo. **Refactorizar:** mejorar la estructura sin cambiar lo que hace.

## Equivalencias
| VS Code | IntelliJ |
|---|---|
| Extensiones (Ctrl+Shift+X) | Plugins (Settings › Plugins › Marketplace) |
| Snippets (`python.json`) | Live Templates |
| `settings.json` | Settings |
| `keybindings.json` | Keymap |
| `launch.json` | Run Configurations |
| `tasks.json` | Macros / acciones al guardar |
| Canal Insiders, `update.mode` | Toolbox App, canales Stable y EAP |

Gestionar módulos: instalar, activar, desactivar (sin borrar) y desinstalar.
**Argumentos:** datos que se pasan al programa al arrancar.

## Un código, varios IDE
El mismo `Main.java` da el mismo resultado en IntelliJ, VS Code o Eclipse porque todos usan el mismo JDK. El IDE solo es la herramienta; el compilador o intérprete es el mismo.

Ver: [[Generar ejecutables]].
