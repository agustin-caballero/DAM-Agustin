---
tipo: apunte
area: dam
tags: [dam, bases-de-datos]
---
# Modelo relacional
Parte de [[Bases de Datos]]. Fuente: `RelationalModel.pdf`.

Propuesto por **Edgar F. Codd en 1970**. Es un modelo **lógico**: organiza los datos en tablas (relaciones) con filas, columnas, claves primarias y foráneas. El [[Modelo Entidad-Relación]] es el plano; el relacional son las tablas reales.

## Cómo es una tabla
- Cada relación tiene un nombre único en la BD.
- Cada fila = un objeto del mundo real (tupla).
- Cada columna = un atributo, todas las celdas del mismo tipo.
- Cada celda guarda **un solo valor**.
- El orden de los atributos da igual. Un atributo no se repite dentro de la misma tabla.

## Esquema y notación
```
STUDENT (DNI, Name, Surname, Phone, DNIDelegate, CodiAula)
  WHERE {DNIDelegate} REFERENCES STUDENT
  AND {CodiAula} REFERENCES CLASSROOM
```
- Tablas en MAYÚSCULAS y singular; atributos en PascalCase; siglas en mayúsculas.
- La **clave primaria se subraya** (en texto plano: se indica con PK).

## Grado y cardinalidad de una TABLA (¡trampa!)
- **Grado** = número de atributos (columnas). STUDENT(DNI, Name, Surname, Telephone) → grado 4.
- **Cardinalidad** = número de filas. Con 3 alumnos → cardinalidad 3.
- **Extensión** = los datos de todas las filas.

## Claves
- **Candidatas:** atributos que identifican cada fila (DNI, NumSS, NumMatricula).
- **Primaria (PK):** la candidata que se elige.
- **Alternativas:** las candidatas no elegidas.
- **Foránea (FK):** atributo que apunta a la PK de otra tabla (o de la misma, en las recursivas). Puede ser NULL si no se exige lo contrario.

Ver: [[Restricciones e integridad referencial]] · [[Del ERD al modelo relacional]].
