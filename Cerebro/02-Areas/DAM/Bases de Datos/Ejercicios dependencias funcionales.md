---
tipo: ejercicios
area: dam
tags: [dam, bases-de-datos, dependencias-funcionales]
---
# Ejercicios dependencias funcionales
Parte de [[Bases de Datos]]. Teoría y receta en [[Dependencias funcionales]].

Enunciado general: identificar atributos y PK, y describir las dependencias completas, parciales y transitivas, justificando cada una.

## Ejercicio 1 · Student Enrolment
> An academy keeps records of the many courses attended by its many students. For each enrolment: student ID, national ID number, student name, course ID, course name, enrolment date and final grade. The student name is identified by its national ID number.

### 1. Atributos
`ENROLMENT (StudentID, NationalID, StudentName, CourseID, CourseName, EnrolmentDate, FinalGrade)`

### 2. Clave primaria
**PK = (StudentID, CourseID)**

- `StudentID` solo no vale: un alumno hace muchos cursos, se repite.
- `CourseID` solo no vale: un curso tiene muchos alumnos, se repite.
- Los dos juntos identifican una matrícula.

**Supuestos** (el enunciado no los dice, hay que escribirlos):
- Un alumno se matricula **una sola vez** en cada curso. Si pudiera repetirlo, la PK sería `(StudentID, CourseID, EnrolmentDate)`.
- Cada alumno tiene un único `StudentID` y un único `NationalID`. Por eso `(NationalID, CourseID)` también es clave **candidata**.
- Cada `CourseID` tiene un único nombre.

### 3. Dependencias

```mermaid
graph LR
  PK["(StudentID, CourseID)"] -->|completa| D[EnrolmentDate]
  PK -->|completa| G[FinalGrade]
  S[StudentID] -->|parcial| N[NationalID]
  N -->|transitiva| SN[StudentName]
  C[CourseID] -->|parcial| CN[CourseName]
```

| Dependencia | Tipo | Por qué |
|---|---|---|
| `(StudentID, CourseID) → EnrolmentDate` | Completa | La fecha es de **ese** alumno en **ese** curso |
| `(StudentID, CourseID) → FinalGrade` | Completa | La nota cambia según el alumno y según el curso |
| `StudentID → NationalID` | Parcial | Basta una parte de la PK |
| `StudentID → StudentName` | Parcial | El nombre no depende del curso |
| `CourseID → CourseName` | Parcial | El nombre del curso no depende del alumno |
| `NationalID → StudentName` | Es el eslabón de la transitiva | Lo dice el enunciado |
| `StudentID → NationalID → StudentName` | Transitiva | El nombre se alcanza a través del DNI, que no es la PK |

También se cumple `NationalID → StudentID` (por el segundo supuesto).

> **Matiz:** como `NationalID` es clave candidata, una definición estricta de la normalización no contaría `StudentID → NationalID` como parcial ni esa cadena como transitiva. En este ejercicio se clasifica respecto a la PK elegida, que es lo que pide el enunciado.

### 4. Respuesta en inglés (para entregar)
**Table:** ENROLMENT (StudentID, NationalID, StudentName, CourseID, CourseName, EnrolmentDate, FinalGrade)

**Primary key:** (StudentID, CourseID). Neither attribute is unique on its own, because a student attends many courses and a course has many students.

**Assumptions:** a student enrols in each course only once; each student has one StudentID and one NationalID; each CourseID has one name.

**Full dependencies**
- (StudentID, CourseID) → EnrolmentDate, FinalGrade: both values belong to a specific student in a specific course, so the whole key is needed.

**Partial dependencies**
- StudentID → NationalID, StudentName: they depend only on the student, not on the course.
- CourseID → CourseName: it depends only on the course, not on the student.

**Transitive dependency**
- StudentID → NationalID → StudentName: the StudentID determines the national ID number, and the national ID number determines the name.
