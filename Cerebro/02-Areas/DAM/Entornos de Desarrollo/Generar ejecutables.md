---
tipo: apunte
area: dam
tags: [dam, entornos, python, java]
---
# Generar ejecutables
Parte de [[Entornos de Desarrollo]] (UT2). Ver [[IDE - VS Code e IntelliJ]].

## Python → PyInstaller
```
pyinstaller --onefile main.py
python -m PyInstaller --onefile main.py
```
Empaqueta el programa, el intérprete y las dependencias en un `.exe`.
- ✅ No hace falta tener Python instalado.
- ❌ Depende del sistema operativo y la arquitectura (un .exe de Windows no va en Linux).

## Java → JAR
- **JAR** (Java Archive): agrupa clases compiladas y recursos. Es ejecutable si el manifiesto está bien configurado.
- IntelliJ: Build › Build Artifacts, o con Maven/Gradle. Ejecutar: `java -jar archivo.jar`.
- `jpackage` crea un instalador.

## Práctica: `De codigo a Ejecutable/`
- `gestor.py`: pide tres notas, calcula la media y dice "Has Aprobado" si es ≥ 5.
- `gestor.spec`: configuración que genera PyInstaller.
- `build/gestor/`: archivos intermedios de PyInstaller (`.toc`, `.pyz`, `.pkg`, `localpycs/*.pyc`, `warn-gestor.txt`, `xref-gestor.html`). No hace falta mirarlos.
- `dist/gestor.exe`: el ejecutable final (~10 MB).
