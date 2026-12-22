---
tipo: apunte
area: dam
tags: [dam, bases-de-datos, dependencias-funcionales]
---
# Dependencias funcionales
Parte de [[Bases de Datos]]. Se apoya en las claves del [[Modelo relacional]].

> Material de clase: `Bases de Datos/Unit 2.75 Normalization.pptx` (diapositivas 3-7). La receta y las pistas de esta nota son añadidas, no vienen en la presentación. Sigue en [[Normalización 1NF a 3NF]].

## La idea
`A → B` se lee "**A determina B**": si sé el valor de A, solo puede haber **un** valor de B.

- `DNI → Nombre` ✅ un DNI es de una sola persona.
- `Nombre → DNI` ❌ puede haber dos personas que se llamen igual.

A es el **determinante** y B el **dependiente**.

**Truco:** pregúntate *"si dos filas tienen el mismo A, ¿están obligadas a tener el mismo B?"*. Si es que sí, `A → B`.

## Los tres tipos
Para clasificarlas primero necesitas la **clave primaria (PK)**.

| Tipo (inglés) | Qué pasa | Ejemplo |
|---|---|---|
| **Completa** (*full*) | B necesita **toda** la PK; quitando un trozo ya no se sabe | `(StudentID, CourseID) → FinalGrade` |
| **Parcial** (*partial*) | B depende de **solo una parte** de una PK compuesta | `CourseID → CourseName` |
| **Transitiva** (*transitive*) | `A → B → C`: C depende de A **a través de** B, que no es la PK | `StudentID → NationalID → StudentName` |

Si la PK es un solo atributo, **no puede haber parciales**.

## Receta para cualquier ejercicio
1. **Lista los atributos**: subraya cada dato que el enunciado dice que se guarda.
2. **Busca la PK**: ¿qué es una fila? Elige el mínimo de atributos que la identifica sin repetirse.
3. **Atributo por atributo**, pregunta: *"¿qué necesito saber como mínimo para conocerlo?"*
4. **Clasifica**:
   - Necesito toda la PK → completa.
   - Me basta un trozo de la PK → parcial.
   - Me lo dice un atributo que no es la PK → transitiva.
5. **Justifica** cada una con una frase del mundo real ("porque cada curso tiene un único nombre").

## Pistas en el enunciado
- "X is identified by Y" → `Y → X`.
- "many students ... many courses" → relación N:M, la PK suele ser **compuesta** (ver [[Cardinalidad y participación]]).
- "For each enrolment..." → te dice qué representa cada fila.

## Ejercicios
- [[Ejercicios dependencias funcionales]]
