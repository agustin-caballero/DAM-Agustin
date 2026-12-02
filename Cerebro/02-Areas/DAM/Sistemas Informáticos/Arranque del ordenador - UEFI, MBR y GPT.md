---
tipo: apunte
area: dam
tags: [dam, sistemas, examen]
---
# Arranque del ordenador: UEFI, MBR y GPT
Parte de [[Sistemas Informáticos]]. Fuente: `SI_Tema2.pdf` (apartados 1.3.10 y 1.4).

## Proceso de arranque (bootstrapping)
1. Al encender se carga la **UEFI** (antes **BIOS**) desde una memoria flash. Su configuración se guarda en memoria **CMOS**, alimentada por una pila **CR2032** de 3 V.
2. **POST** (Power On Self Test): autocomprobación. Si falla, pitidos: 1 corto = todo bien; 2 cortos = error de CMOS; 1 largo + 1 corto = error de RAM (varía según fabricante).
3. Se carga el **bootloader** desde el disco indicado (o por red con **PXE**).
4. El bootloader carga el **sistema operativo**.

Algunas placas tienen **Dual BIOS** (M_BIOS + B_BIOS de respaldo).

Entrar en la UEFI: tecla al arrancar (Supr, F2, F1, F10, F12; en portátiles a veces con Fn). Desde Windows: Configuración › Recuperación › Inicio avanzado › Reiniciar ahora › Solucionar problemas › Opciones avanzadas › **Configuración de firmware UEFI**. Fabricantes: AMI, Phoenix (Award).
En la UEFI se puede ver el hardware, cambiar el orden de arranque, **activar la virtualización** y poner contraseña.

## MBR vs GPT
| | **MBR** (Master Boot Record) | **GPT** (GUID Partition Table) |
|---|---|---|
| Dónde | Sector 0 del disco: bootloader + tabla de particiones | Usado por sistemas UEFI |
| Tamaño máx. de partición | **2 TB** | Mucho mayor |
| Particiones primarias | Máx. **4** | Muchas más (128 en Windows) |
| Identificadores | — | Únicos globales (GUID) |
| Fiabilidad | Una sola copia | Más fiable (copia de seguridad de la tabla) |
| Ventaja | Compatible con equipos BIOS antiguos | Discos grandes, más particiones, más seguro |

Windows 11 exige UEFI con **Secure Boot** → disco GPT.

## Software de un sistema informático (1.4)
- **Por función:** de base o sistema (SO, drivers), de programación, de aplicación (general u específico).
- **Por licencia:** propietario/privativo (ej. Windows) y libre (ej. GPL, GNU/Linux). **Open source** = se distribuye con el código fuente.
