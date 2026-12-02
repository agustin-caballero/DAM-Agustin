---
tipo: apunte
area: dam
tags: [dam, bases-de-datos]
---
# Modelo Entidad-Relación (ER)
Parte de [[Bases de Datos]]. Fuente: `er model.pdf`.

Modelo **conceptual** de alto nivel para diseñar bases de datos: entidades, atributos y relaciones, sin depender de ningún SGBD.

## Elementos (notación Chen)
| Elemento | Símbolo | Significado |
|---|---|---|
| Entidad | ▭ rectángulo | Objeto o concepto del que guardamos datos (STUDENT, COURSE) |
| Atributo | ◯ óvalo | Propiedad de la entidad. Se convierte en columna |
| Atributo clave | óvalo subrayado | Identifica cada instancia (clave primaria) |
| Relación | ◇ rombo | Asociación entre entidades. Puede tener atributos propios |
| Herencia | ▽ triángulo invertido | Relación padre-hijo (superclase-subclase) |

Las líneas entidad-relación llevan la cardinalidad; las líneas entidad-atributo nunca se etiquetan.

## Tipos de atributo
- **Simple:** no se puede dividir sin perder significado.
- **Compuesto:** se divide en partes con significado (ej. apellidos).
- **Derivado:** se calcula a partir de otros (ej. edad a partir de la fecha de nacimiento).
- Puede valer **NULL** (sin valor).

## Convenciones de nombres
- Entidades en MAYÚSCULAS y en singular, sin tildes: `STUDENT`.
- Atributos en **PascalCase**: `TelefonMobil`. Siglas en mayúsculas: `DNI`.

## Grado de una relación
Número de entidades que asocia: **unaria/recursiva** (1, la entidad consigo misma), **binaria** (2), **ternaria** (3; conectividades 1:1:1, 1:1:N, 1:M:N, M:N:P).

## Fases del diseño de una BD
1. **Conceptual:** recoger información (entrevistas, documentación, observación) y hacer el diagrama ER.
2. **Lógico:** traducir al modelo del SGBD, casi siempre el [[Modelo relacional]].
3. **Físico:** índices, espacio, buffers, parámetros del SGBD.

Siguiente: [[Cardinalidad y participación]].
