---
tipo: apunte
area: dam
tags: [dam, bases-de-datos, examen]
---
# Del ERD al modelo relacional
Parte de [[Bases de Datos]]. Fuentes: `RelationalModel.pdf`, `From ERD to Relational Model.pdf`, `ERD to Relational TABLE.pdf`.
Lo más importante del examen del 13-11-2026.

## Reglas básicas
- Cada **entidad → tabla**. Sus atributos → columnas. Su PK → PK de la tabla.
- Lo que cambia es qué hacer con cada **relación**, según grado, cardinalidad y [[Cardinalidad y participación|participación]].

## Binarias
| Caso | Transformación |
|---|---|
| **N:M** | Siempre **tabla nueva**. PK = las dos FK juntas. Los atributos de la relación van a esa tabla |
| **1:N**, lado N obligatorio `(1,1)` | La PK del lado 1 viaja como FK al lado N, con **NOT NULL** |
| **1:N**, lado N opcional `(0,1)` | FK al lado N (puede ser NULL). Alternativa: tabla nueva con PK = FK del lado N, para evitar NULL |
| **1:1**, los dos obligatorios | **Fusionar** en una sola tabla si se puede |
| **1:1**, los dos opcionales | Tabla nueva. Alternativa: propagar la clave con **UNIQUE** |
| **1:1**, uno obligatorio y otro opcional | La PK viaja al lado **opcional** como FK **UNIQUE** (y NOT NULL) |

## Unarias / recursivas
- **1:1** → FK a la misma tabla con **UNIQUE** (+ NOT NULL si es obligatoria). Alternativa si es opcional: tabla nueva con las dos FK UNIQUE.
- **1:N** → FK a la misma tabla (NOT NULL si el lado N es obligatorio). Alternativa si es opcional: tabla nueva.
- **N:M** → tabla nueva con la PK de la entidad **dos veces**, con nombres distintos.
- La FK nunca puede llamarse igual que la PK: `DNIDelegate`, `SupervisorID`, `IDAssignaturaRequerida`.
- Una tabla nueva **no garantiza la participación obligatoria**; solo sirve para casos opcionales.

```
EMPLOYEE (CodEmpl, Name, Telephone, CodManager)
  WHERE {CodManager} REFERENCES EMPLOYEE
PIECE (CodPiece, Description)
MAKES (CodPiece, CodPiece_Makes)
  WHERE {CodPiece} REFERENCES PIECE AND {CodPiece_Makes} REFERENCES PIECE
```

## Ternarias
Siempre **tabla nueva** con las tres FK y los atributos de la relación. La PK depende de la cardinalidad (regla: la PK incluye las FK de los lados N):
| Cardinalidad | Clave primaria |
|---|---|
| N:N:N (M:N:P) | Las tres FK |
| 1:N:N | Las FK de los dos lados N |
| 1:1:N | La FK del lado N + la de uno de los lados 1 |
| 1:1:1 | Dos FK cualesquiera |

> ⚠️ La tabla resumen de `ERD to Relational TABLE.pdf` tiene las filas de ternarias **desplazadas** (pone "todas las FK" en 1:1:1). Lo correcto es lo de esta tabla, que coincide con las diapositivas 22-26 de `RelationalModel.pdf` y la 13 de `From ERD...`. Para 1:1:N, `From ERD...` dice "solo la FK del lado N"; `RelationalModel.pdf` añade una de las FK del lado 1. Pregunta al profe cuál quiere.

## Herencia
Una tabla para la superclase y otra por subclase. La PK del padre pasa a cada hija como **PK y FK a la vez** (como una 1:1 con un lado obligatorio y otro opcional).
```
PERSON (DNI, Name, Surname, Telephone)
PROFESSOR (DNI, Salary) WHERE {DNI} REFERENCES PERSON
STUDENT (DNI) WHERE {DNI} REFERENCES PERSON
```

Practica: [[Ejercicios ERD a relacional]].
