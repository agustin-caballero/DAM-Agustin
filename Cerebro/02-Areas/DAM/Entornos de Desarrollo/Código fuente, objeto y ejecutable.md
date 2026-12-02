---
tipo: apunte
area: dam
tags: [dam, entornos]
---
# Código fuente, objeto y ejecutable
Parte de [[Entornos de Desarrollo]] (UT1, apartados 1.1-1.4).

## Tres tipos de código
- **Fuente:** lo que escribe el programador.
- **Objeto:** el resultado de traducir el fuente.
- **Ejecutable:** listo para ejecutarse (objeto + bibliotecas, unido por el **enlazador**).

## Herramientas
- **Compilador:** traduce todo el programa antes de ejecutarlo y genera código objeto.
- **Intérprete:** traduce y ejecuta a la vez, línea a línea.
- **Ensamblador:** de ensamblador a código máquina.
- **Enlazador (linker):** une el código objeto con las bibliotecas.
- **Depurador:** ayuda a encontrar y corregir errores.

## Java: compilación + máquina virtual
`.java` → **javac** → **bytecode** (`.class`) → **JVM**.
El bytecode es intermedio e independiente de la plataforma: "escríbelo una vez, ejecútalo en cualquier sitio".
- **JDK:** herramientas para desarrollar (incluye javac). **JRE:** lo necesario para ejecutar. **JVM:** ejecuta el bytecode.

## Lenguajes según su nivel
| Nivel | Cómo es | Necesita |
|---|---|---|
| Bajo (máquina) | 0 y 1, lo entiende el ordenador directamente | Nada |
| Intermedio (ensamblador) | Mnemotécnicos | Ensamblador |
| Alto (Python, Java) | Cercano al lenguaje humano | Compilador o intérprete |

Alto nivel: más fácil de aprender y mantener, pero necesita traducción y suele ser menos eficiente.

## Paradigmas (UT1 1.2)
Imperativo, estructurado, orientado a objetos, funcional, declarativo, lógico, orientado a eventos, reactivo e híbridos (la mayoría de lenguajes actuales mezclan varios).

Siguiente: [[Fases y ciclos de vida del software]].
