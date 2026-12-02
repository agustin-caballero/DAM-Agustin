---
tipo: asignatura
area: dam
tags: [dam, programacion, python]
---
# 🐍 Programación (Python, con Jumi)
Parte de [[_DAM (MOC)]]. Ver también [[Programación (Java)]].

**Material en el repo:** `Programacion Jumi(PYTHON)/`. Se programa con VS Code ([[IDE - VS Code e IntelliJ]]).

## Ejercicios
| Archivo | Qué hace | Conceptos |
|---|---|---|
| `Hotel.py` | `dar_bienvenida(nombre)` y `mostrar_habitacion(nombre, numero)` para tres clientes | Funciones con `return`, concatenar con `str()` |
| `cine.py` | `puede_entrar(edad)` (≥ 18) y `precio_entrada(edad)` (8 € adulto, 5 € menor) | Booleanos, `if/else` |
| `tienda.py` | `calcular_precio(precio, cantidad)` y `aplicar_iva(precio)` (× 1,21) | Funciones que encadenan resultados |
| `BubblesortEj1.py` | Ordena una carrera (lista de `[nombre, tiempo]`) por tiempo y saca el podio; luego por nombre | **Bubble sort**, listas de listas, intercambio `a, b = b, a`, funciones anidadas |

## Bubble sort
```python
for i in range(n - 1):
    for j in range(n - 1 - i):        # cada pasada deja el mayor al final
        if lista[j][1] > lista[j + 1][1]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]
```
Complejidad O(n²). Comparar `[0]` ordena por nombre y `[1]` por tiempo.

## Otros
- `.vscode/settings.json`: usa el Python del sistema como entorno.
- [[Generar ejecutables]]: práctica con PyInstaller (`gestor.py`, de Entornos).
