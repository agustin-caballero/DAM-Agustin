---
tipo: apunte
area: dam
tags: [dam, entornos, examen]
---
# Metodologías ágiles, Scrum y Kanban
Parte de [[Entornos de Desarrollo]] (UT1, 1.9.2). Viene de [[Fases y ciclos de vida del software]].

## Manifiesto Ágil: 4 valores
"Valoramos más lo de la izquierda que lo de la derecha" (lo de la derecha también importa, pero menos):
1. **Individuos e interacciones** sobre procesos y herramientas.
2. **Software que funciona** sobre documentación extensiva.
3. **Colaboración con el cliente** sobre negociación de contratos.
4. **Respuesta al cambio** sobre seguir un plan.

## Scrum
Marco ágil con periodos cortos llamados **sprints**.
- **3 pilares:** transparencia, inspección, adaptación.
- **5 valores:** compromiso, valentía, enfoque, apertura, respeto.
- **3 roles:** Product Owner (qué y con qué prioridad) · Scrum Master (que se siga Scrum, quita obstáculos) · Developers.
- **5 eventos** (tiempos para sprints de 1 mes):
  | Evento | Para qué | Máx. |
  |---|---|---|
  | Sprint | Periodo de desarrollo | 1 mes |
  | Sprint Planning | Planificar el sprint | 8 h |
  | Daily Scrum | Progreso y plan del día | 15 min |
  | Sprint Review | Revisar el producto con el cliente | 4 h |
  | Sprint Retrospective | Mejorar la forma de trabajar | 3 h |
- **3 artefactos y su compromiso:**
  | Artefacto | Compromiso |
  |---|---|
  | Product Backlog (lista priorizada) | Product Goal |
  | Sprint Backlog (objetivo + tareas + plan) | Sprint Goal |
  | Incremento (resultado funcional) | Definition of Done |
- Extra: **Planning Poker** (estimar en equipo), **velocidad** (trabajo terminado por sprint).

## Kanban
Tablero visual y **flujo continuo**. Sin roles ni reuniones obligatorias. **Límites WIP** (Work In Progress) para no hacer demasiado a la vez. Mide **tiempo de ciclo** y rendimiento.

## Comparativa
| | Cascada | Scrum | Kanban |
|---|---|---|---|
| Organización | Fases secuenciales | Sprints | Flujo continuo |
| Planificación | Toda al inicio | Por sprint | Continua |
| Cambios | Difíciles | Se adaptan cada sprint | En cualquier momento |
| Entregas | Al final | Periódicas e incrementales | Continuas |
| Cliente | Al principio y al final | En cada Review | Continuo |
| Documentación | Mucha | La justa | La justa |
| Riesgo | Se descubre tarde | Se detecta cada sprint | Visible en el tablero |
| Mide | — | Velocidad | Tiempo de ciclo |
