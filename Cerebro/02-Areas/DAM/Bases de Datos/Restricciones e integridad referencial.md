---
tipo: apunte
area: dam
tags: [dam, bases-de-datos, sql]
---
# Restricciones e integridad referencial
Parte de [[Bases de Datos]]. Fuente: `From ERD to Relational Model.pdf`.

## Tipos de restricciones
- **Inherentes:** las impone el propio [[Modelo relacional]] (nombre de tabla único, todas las filas con las mismas columnas).
- **Semánticas:** las pone el diseñador para reflejar el mundo real:
  - `PRIMARY KEY` — identifica cada registro.
  - `UNIQUE` — sin duplicados. Se usa para forzar relaciones **1:1**.
  - `NOT NULL` — sin nulos. Se usa para forzar participación **obligatoria**.
  - `FOREIGN KEY` — integridad referencial.

## Qué pasa al borrar o actualizar algo referenciado
| Opción | Efecto |
|---|---|
| `CASCADE` | Se borran/actualizan también las filas que lo referencian |
| `RESTRICT` | No deja borrar/actualizar mientras haya filas que lo referencien |
| `SET NULL` | La FK de las filas que lo referencian pasa a NULL |
| `SET DEFAULT` | La FK pasa a su valor por defecto |

## Triggers
Restricción procedimental: cuando se cumple una condición se ejecutan acciones.
```sql
CREATE TRIGGER check_salary BEFORE INSERT ON Employees
FOR EACH ROW
BEGIN
  IF NEW.salary < 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Salary cannot be negative';
  END IF;
END;
```
