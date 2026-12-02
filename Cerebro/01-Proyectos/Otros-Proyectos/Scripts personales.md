---
tipo: proyecto
estado: activo
tags: [python, windows, scripts]
---
# Scripts personales
Parte de [[_Otros Proyectos (MOC)]].

## `Python Scripts/auto_w.py`
Mantiene pulsada la tecla **W** de forma repetida (20 ms pulsada, 20 ms suelta) usando `SendInput` de la API de Windows con scancodes, mediante `ctypes`.
- Al arrancar espera 3 s para que hagas clic en la ventana destino.
- Se para con **F8** (o Ctrl+C).
- Uso típico: auto-caminar en un juego.

## `git-push-shutdown.bat` (raíz del repo)
Hace `git add .`, commit automático "Auto-commit antes de apagar (fecha hora)", `git push` y apaga el PC en 10 s.

> ⚠️ **No funciona tal cual en este PC:**
> - Hace `cd` a `C:\Users\Administrator\Documents\DAM-Agustin`, pero el repo está en `C:\Users\agus\Documents\DAM-Agustin`.
> - Hace `git push origin main`, pero la rama es **`master`**.
> Resultado: el push falla y el PC se apaga igual.

Ver [[Git]].
