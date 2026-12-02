---
tipo: apunte
area: dam
tags: [dam, sistemas, linux, windows]
---
# Instalación de Linux y Windows
Parte de [[Sistemas Informáticos]]. Fuente: `SI_Tema2.pdf` (2.5).

## Linux
- Creado por **Linus Torvalds** a partir de MINIX (Andrew Tanenbaum, 1987). Proyecto **GNU** (1988, Richard Stallman). **POSIX:** estándar IEEE para sistemas Unix-like.
- **Estructura:** hardware → **kernel** → **shell** → aplicaciones.
- Versiones del kernel: mainline, stable, longterm (kernel.org).
- **Ubuntu** (Canonical): versión cada 6 meses, **LTS** cada 2 años. Nombre animal + adjetivo (22.04 *Jammy Jellyfish*). Escritorio GNOME; sabores Kubuntu (KDE), Lubuntu (LXQt), Xubuntu (Xfce)...
- **Requisitos Ubuntu Desktop:** CPU de 2 núcleos 64 bits a 2 GHz, 4 GB RAM, 25 GB de disco, internet recomendado, DVD/USB o ISO.
- **Particiones:** EFI System Partition (FAT32, `/boot/efi`) y raíz `/` (ext4). Recomendables aparte: `/home` (reinstalar sin perder archivos), `swap`, `/var`, `/tmp`. Se guardan en `/etc/fstab`.
- Herramientas: `sudo apt install gparted`, `cfdisk`. Tras instalar las Guest Additions: `reboot`.

## Windows
- Microsoft, fundada en 1975 por Bill Gates y Paul Allen. Windows 1.0 (1985) iba sobre MS-DOS; desde Windows 95 es un SO completo.
- **Windows Server:** NT, 2000, 2003, 2008, 2012, 2016, 2019, 2022.
- **Ediciones de Windows 11:** Home, Pro (BitLocker, escritorio remoto, dominio/Active Directory), Pro for Workstations, Enterprise, Education/Pro Education, SE.
- **Requisitos clave de Windows 11:** arranque seguro UEFI (**Secure Boot**) y chip **TPM 2.0** activado en la UEFI.
- Documentar siempre la instalación.

Ver: [[Virtualización y contenedores]] para instalarlos en una VM.
