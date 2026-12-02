---
tipo: apunte
area: dam
tags: [dam, bases-de-datos]
---
# Cardinalidad y participación
Parte de [[Bases de Datos]]. Fuentes: `Cardinality.pdf`, `er model.pdf`.

## Cardinalidad (mapping cardinality)
Cuántas instancias de una entidad se pueden asociar con instancias de la otra.
- **1:1** — una con una (ejemplo del PDF: un trozo de pizza por persona).
- **1:N / N:1** — una con muchas (una bodega vende muchos vinos; cada vino es de una bodega). La más común.
- **N:M** — muchas con muchas (bodegas y empresas de reparto).

## Participación (mín,máx)
Precisa el mínimo y el máximo de cada lado:
- `(1,1)` exactamente uno (obligatorio)
- `(0,1)` cero o uno (opcional)
- `(0,N)` cero o muchos
- `(1,N)` uno o muchos

**Clave:** `1:1` dice el tipo de relación; `(mín,máx)` dice si es **obligatoria u opcional**.
Ejemplo: STUDENT (0,1) — (1,1) LOCKER → un alumno puede tener 0 o 1 taquilla; cada taquilla es de exactamente 1 alumno.

## Cómo leer los enunciados
- "may" / "can" / "puede" → opcional (mínimo 0).
- "must" / "exactly" / "debe" → obligatorio (mínimo 1).
- Si no dice nada de obligatoriedad, se considera **opcional**.

## Recursiva (reflexiva)
Una entidad relacionada consigo misma con **roles**. Ejemplo: EMPLOYEE supervisa a EMPLOYEE.
- Rol jefe: (0,N) — un empleado puede no mandar a nadie o a muchos.
- Rol subordinado: (0,1) — el CEO no tiene jefe; los demás, uno.

## Herencia
Una entidad específica comparte los atributos comunes de una más general (padre-hijo), para no repetirlos.

Siguiente: [[Del ERD al modelo relacional]].
