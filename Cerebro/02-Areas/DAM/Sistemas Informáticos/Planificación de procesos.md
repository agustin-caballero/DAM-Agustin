---
tipo: apunte
area: dam
tags: [dam, sistemas, examen, ejercicios]
---
# Planificación de procesos
Parte de [[Sistemas Informáticos]]. Viene de [[Tipos de sistemas operativos]].
No está en el PDF: se explica en los [[Vídeos de repaso]] de SI (capítulos "Fórmulas de planificación" y ejercicios 1-7).

## Fórmulas
- **Tiempo de retorno** (o de estancia) = instante de fin − instante de llegada
- **Tiempo de espera** = tiempo de retorno − tiempo de ejecución (ráfaga)
- Medias: se suman los de todos los procesos y se divide entre el número de procesos.

## Algoritmos
| Algoritmo | Cómo elige | ¿Expulsivo? |
|---|---|---|
| **FIFO / FCFS** | El que llegó primero | No |
| **SJF** | El de ráfaga más corta entre los que esperan | No |
| **SRTF** | El que tiene **menos tiempo restante**; si llega uno más corto, expulsa al actual | Sí |
| **Prioridad** | El de mayor prioridad | No |
| **Prioridad expulsiva** | Igual, pero expulsa si llega uno más prioritario | Sí |
| **Round Robin (RR)** | Turnos de tamaño **quantum**; si no acaba, vuelve al final de la cola | Sí |

Trampa típica de RR: si en el mismo instante llega un proceso nuevo y otro agota su quantum, el **nuevo entra antes en la cola** (convenio habitual; confírmalo con el profe).

## Ejercicio del examen (Round Robin, q = 2)
Procesos 1-5 · llegada 0, 2, 3, 5, 8 · ejecución 7, 3, 4, 2, 2.

Diagrama de Gantt:
```
| P1 | P2 | P1 | P3 | P2 | P4 | P1 | P5 | P3 | P1 |
0    2    4    6    8    9    11   13   15   17   18
```
| Proceso | Llegada | Ejecución | Fin | Retorno | Espera |
|---|---|---|---|---|---|
| P1 | 0 | 7 | 18 | 18 | 11 |
| P2 | 2 | 3 | 9 | 7 | 4 |
| P3 | 3 | 4 | 17 | 14 | 10 |
| P4 | 5 | 2 | 11 | 6 | 4 |
| P5 | 8 | 2 | 15 | 7 | 5 |
| **Media** | | | | **10,4** | **6,8** |

(Calculado con el convenio de arriba.)
