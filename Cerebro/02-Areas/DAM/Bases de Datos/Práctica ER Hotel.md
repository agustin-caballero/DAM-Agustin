---
tipo: practica
area: dam
tags: [dam, bases-de-datos, practica]
---
# Práctica ER Hotel
Parte de [[Bases de Datos]]. Archivo: `Bases de Datos/er_hotel.drawio` (se abre con draw.io / diagrams.net).

Diagrama [[Modelo Entidad-Relación|ER]] de reservas de hotel.

## Entidades y atributos
- **HOTEL:** HotelID, Name, Adress, TelephoneNumber, YearOfConstruction
- **CATEGORY:** CategoryID, Description, VATRate
- **ROOM:** Code, Type
- **TRAVEL AGENCY:** AgencyID, Name
- **INDIVIDUAL:** IndividualID, Name, Adress, TelephoneNumber

## Relaciones
| Relación | Entidades | Atributos de la relación |
|---|---|---|
| ClassifiedIn | HOTEL — CATEGORY | — |
| Has | HOTEL — ROOM | — |
| Reserve | TRAVEL AGENCY — ROOM | StartDate, EndDate, Price, PersonName |
| ReservedBy | INDIVIDUAL — ROOM | StartDate, EndDate, Price |

El diagrama usa las etiquetas `1:N`, `N:1`, `N:M`, `(1,1)` y `(1,N)`; ábrelo para ver en qué línea está cada una.

Ejercicio pendiente: pasarlo a esquema relacional con [[Del ERD al modelo relacional]] (Reserve y ReservedBy son N:M → tabla nueva cada una).
