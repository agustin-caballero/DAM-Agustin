---
tipo: apunte
area: dam
tags: [dam, bases-de-datos, normalizacion]
---
# Normalización 1NF a 3NF
Parte de [[Bases de Datos]]. Se apoya en las [[Dependencias funcionales]].
Fuente: `Bases de Datos/Unit 2.75 Normalization.pptx`.

**Normalizar** = partir una tabla grande en tablas pequeñas relacionadas, para no repetir datos.

Evita tres **anomalías**:
| Anomalía | Problema |
|---|---|
| Inserción | No puedo guardar un trabajo nuevo si ningún empleado lo tiene |
| Actualización | Si cambia el nombre de un trabajo, hay que cambiarlo en muchas filas |
| Borrado | Si borro al único camarero, desaparece que existía "camarero" |

**Antes de empezar:** filas sin duplicados, PK única y no nula, cada columna con su tipo de dato.

## Las tres formas
Van en orden: cada una exige cumplir la anterior.

| Forma | Regla | Frase |
|---|---|---|
| 1NF | Valores atómicos y sin grupos repetidos | Una celda, un valor |
| 2NF | 1NF + sin dependencias parciales | Depende de **toda** la clave |
| 3NF | 2NF + sin dependencias transitivas | Depende de **nada más** que la clave |

Con una PK de un solo atributo, una tabla en 1NF ya cumple 2NF.

## Ejemplo de la presentación (empleados)

### Sin normalizar
| employee_id | name | job_code | job | state_code | home_state |
|---|---|---|---|---|---|
| E001 | Alice | J01 | Chef | 26 | Michigan |
| E001 | Alice | J02 | Waiter | 26 | Michigan |
| E002 | Bob | J02, J01 | Waiter, Chef | 56 | Wyoming |
| E002 | Bob | J03 | Bartender | 56 | Wyoming |
| E003 | Alice | J01, J03 | Chef, Bartender | 56 | Wyoming |

### 1NF
Se separa cada valor múltiple en su propia fila. PK = `(employee_id, job_code)`.

### 2NF
Parciales: `employee_id → name, state_code, home_state` y `job_code → job`.

- EMPLOYEE (**employee_id**, name, state_code, home_state)
- JOB (**job_code**, job)
- EMPLOYEE_JOB (**employee_id**, **job_code**), las dos son FK

### 3NF
Transitiva: `employee_id → state_code → home_state`.

- EMPLOYEE (**employee_id**, name, state_code FK)
- STATE (**state_code**, home_state)
- JOB (**job_code**, job)
- EMPLOYEE_JOB (**employee_id**, **job_code**)

(En estos esquemas la PK va en negrita.)

## Ojo con la diapositiva 6
Está redactada de forma liosa. Lo que quiere decir: en una tabla con PK `(student_id, subject_id)`, como `student_name` se obtiene solo con `student_id`, esa es la **dependencia parcial**.

## Más allá de 3NF
La presentación sigue con superclave, BCNF, 4NF y 5NF (diapositivas 20-27). No están resumidas aquí todavía.
