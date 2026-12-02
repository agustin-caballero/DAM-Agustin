---
tipo: apunte
area: dam
tags: [dam, sistemas, examen]
---
# Tipos de sistemas operativos
Parte de [[Sistemas Informáticos]]. Fuente: `SI_Tema2.pdf` (2.1-2.2).

## Qué es
Software base que pone el ordenador en marcha (justo después del POST, ver [[Arranque del ordenador - UEFI, MBR y GPT]]) y gestiona los recursos para que funcionen las aplicaciones. Se usa por **GUI** (interfaz gráfica) o **CLI** (línea de comandos). Los servidores suelen ir sin GUI: más rendimiento y seguridad.

## Funciones del sistema operativo
- Controlar y administrar el **sistema de archivos**.
- Gestionar los **procesos** (ver [[Planificación de procesos]]).
- Gestionar la **memoria**.
- Gestionar los **usuarios**.
- Mantener la **seguridad**.
- Gestionar la **entrada/salida**.

Ver los recursos en Windows: Administrador de tareas (Ctrl+Mayús+Esc) › Rendimiento; o "Información del sistema".

## SO actuales
| SO | Datos clave |
|---|---|
| Windows | Propietario, Microsoft. Sistema de archivos **NTFS**. Windows Server para servidores |
| macOS | Apple. Sistema de archivos **APFS** (antes HFS/HFS+). Versiones con nombres de California |
| GNU/Linux | Libre. Distribuciones: Ubuntu, Debian, Mint, Fedora... Sistema de archivos **ext4** |
| iOS | Núcleo híbrido XNU ("X is Not Unix") |
| Android | Núcleo Linux monolítico, Apache 2.0 + GPLv2 |
| Chrome OS | Kernel Linux + interfaz tipo Chrome |

Historia: UNIX (1969, Thompson y Ritchie, Bell Labs, también crearon C). El "tiempo UNIX" cuenta segundos desde el 1-1-1970.

## Clasificaciones
**Por estructura**
- **Monolítico:** un solo programa con módulos que se llaman entre sí. Poco flexible y menos protegido. Mejor: **micronúcleo**; o **híbrido**.
- **Jerárquico (capas/anillos):** cada capa habla con la de al lado; el núcleo, lo más protegido.
- **Máquina virtual:** cada proceso cree tener una máquina para él.
- **Cliente-servidor:** procesos clientes y servidores; núcleo pequeño.

**Por tiempo de respuesta**
- **Por lotes:** procesos uno tras otro, sin interacción (EXEC II).
- **Tiempo compartido / interactivos:** el procesador se reparte entre procesos (CTSS, Windows, Linux).
- **Tiempo real (RTOS):** respuesta inmediata; sistemas embebidos (VxWorks, FreeRTOS).

**Por número de usuarios:** **monousuario** (MS-DOS, primeros Windows) / **multiusuario** (Linux, Windows Server).
**Por número de procesos:** **monotarea** (MS-DOS) / **multitarea** (todos los actuales).
**Por número de procesadores:** **monoproceso** (MS-DOS, Windows antes de NT) / **multiproceso** (simétrico o asimétrico).
**Por trabajo en red:** **centralizado** (todos los recursos en un equipo; si comparte en red = NOS) / **distribuido** (varios equipos que el usuario ve como uno).
