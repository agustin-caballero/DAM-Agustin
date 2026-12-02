---
tipo: ejercicios
area: dam
tags: [dam, bases-de-datos, ejercicios]
---
# Ejercicios ERD a relacional
Parte de [[Bases de Datos]]. Aplica [[Del ERD al modelo relacional]].

## Activity 2.5.1 (resuelta)
Archivo: `Bases de Datos/Examen 13-11-2026/Activity 2.5.1 - Victoria Bibiloni Pons.pdf`.

| # | Enunciado | Solución |
|---|---|---|
| 1 | Un departamento emplea a muchas personas; una persona, como mucho, en un departamento | `PERSON(PersonID, Name, DepartmentID)` FK → DEPARTMENT |
| 2 | Un gerente dirige como mucho un departamento y viceversa | `DEPARTMENT(DepartmentID, Name, ManagerID UNIQUE)` FK → MANAGER |
| 3 | Autores y libros, N:M | `WRITES(AuthorID, BookID)` |
| 4 | Un profesor da muchos cursos; un curso lo da exactamente un profesor | `COURSE(CourseID, Name, LecturerID NOT NULL)` |
| 5 | Pedidos y productos, N:M | `BUY(OrderID, ProductID)` |
| 6 | Un cliente hace muchos pedidos; un pedido es de exactamente un cliente | `ORDER(OrderID, Description, CustomerID NOT NULL)` |
| 7 | Un empleado supervisa a muchos; cada uno tiene como mucho un supervisor | `EMPLOYEE(EmployeeID, Name, SupervisorID)` FK → EMPLOYEE |
| 8 | Alumnos y clubes N:M con fecha de alta | `JOINS(ClubID, StudentID, JoinDate NOT NULL)` |
| 9 | Médico-paciente-medicamento con fecha y dosis | `PRESCRIPTION(DoctorID, PatientID, MedicationID, PrescriptionDate, Dosage)` |
| 10 | País y capital, 1:1 los dos obligatorios | `COUNTRY(CountryID, Name, CapitalID UNIQUE NOT NULL)` (o fusionar) |

Pistas de la actividad: "may/can" = posibilidad; "must/exactly" = obligación; si no se dice, es opcional; si caben clave propagada y tabla nueva, escribe las dos.

## Enunciados del vídeo (sin solución)
Archivo: `Enunciados_ERD_a_Relacional.pdf` (19 páginas, inglés + traducción). Para cada uno: 1) diagrama ER con (mín,máx), 2) tipo y participación, 3) esquema relacional.
- **A. Unarias:** 1:1 obligatorias (país-frontera, compañero de entrenamiento, pareja de baile), 1:1 opcionales (matrimonio, mentor, compañero de estudio), 1:1 mixtas (suplente, invitación, compañero de lectura), 1:N (jefe, categoría padre, tarea padre, carpetas, respuestas a comentarios), N:N (piezas, seguidores, prerrequisitos).
- **B. Binarias:** 1:1 (país-capital, pasaporte, portátil, gerente, taquilla, camión, carnet...), 1:N y N:M.
- **C. Ternarias y herencia.**

Los vídeos que los resuelven están en [[Vídeos de repaso]].
