---
tipo: apunte
area: dam
tags: [dam, sistemas, examen]
---
# Virtualización y contenedores
Parte de [[Sistemas Informáticos]]. Fuente: `SI_Tema2.pdf` (2.4).

## Concepto
Crear varios entornos virtuales (**máquinas virtuales**) en un mismo equipo físico, cada uno con su SO.
Ventajas: menos costes de hardware, más seguridad (aislamiento), flexibilidad, varios SO a la vez, probar un SO antes de instalarlo.

**Nube** (≠ virtualización, aunque la usa): IaaS (AWS, Azure, Google Compute Engine), PaaS (Heroku, Google App Engine), SaaS (Office 365, Dropbox, Google Workspace). Nube híbrida = parte local y parte en el proveedor.

## Tipos de virtualización del hardware
- **Tipo 1 (nativa / bare metal):** el hipervisor va directamente sobre el hardware. Ej.: **Hyper-V**, VMware ESXi.
- **Tipo 2 (hospedada):** el hipervisor va sobre un SO ya instalado (**host/anfitrión**); el SO virtualizado es el **guest/invitado**. Ej.: **VirtualBox**, VMware Workstation Player.
- **Híbrida:** corre sobre un SO como la tipo 2, pero accede directamente al hardware como la tipo 1.

Requiere **virtualización asistida por hardware** (HAV): Intel VT o AMD-V, a veces hay que activarla en la UEFI. Se comprueba en Administrador de tareas › Rendimiento › CPU › "Virtualización: Habilitado".

## VirtualBox
Tipo 2, de Oracle, licencia GPL v3.
- **Extension Pack:** USB 2.0/3.0, webcam, escritorio remoto, cifrado de discos, NVMe, arranque PXE. Debe ser la **misma versión** que VirtualBox.
- **Guest Additions:** en el invitado; integran el ratón, carpetas y portapapeles compartidos, arrastrar y soltar, hora. Se instalan desde Dispositivos › Insertar imagen de CD de las Guest Additions.
- **PAE/NX:** necesario si el invitado es de 32 bits y se quieren más de 4 GB de RAM.
- **Guardar el estado / recuperar una VM** (pregunta 7 del examen): al cerrar se puede elegir *Guardar el estado de la máquina* (se congela tal cual y vuelve igual), *Enviar señal de apagado* o *Apagar*. Las **instantáneas (snapshots)** guardan un punto al que volver ("Restaurar instantánea"). Para mover o recuperar una VM: **Exportar/Importar servicio virtualizado** (.ova) o *Máquina › Añadir* el archivo `.vbox` existente. *(Esto no está en las fotos del libro; viene del capítulo "VirtualBox" de los vídeos y del manual de VirtualBox.)*
- No asignes a la VM más recursos de los que puede ceder el equipo físico.

## Otros hipervisores
- **VMware Workstation Player:** tipo 2 (en macOS: VMware Fusion). VMware también tiene vSphere/ESXi (tipo 1).
- **Hyper-V:** tipo 1 de Microsoft, solo en Windows Pro, Enterprise y Education (no Home). Se activa en Panel de control › Programas › Activar o desactivar características de Windows. Relacionado: Plataforma de máquina virtual (necesaria para **WSL2**) y Subsistema de Windows para Linux.

## Contenedores
No llevan un SO entero: comparten el del host mediante el **motor de contenedores**, y cada uno lleva solo la app y sus bibliotecas. Más pequeños, portables y ligeros que las VM. Sirven para microservicios y para que una app funcione igual en cualquier entorno.
- **Docker:** el más usado, libre (Apache 2.0); Docker Desktop para Windows, macOS y Linux.
