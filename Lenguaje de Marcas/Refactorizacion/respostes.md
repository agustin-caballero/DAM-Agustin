# Técnicas de refactorización en Python — Respuestas

Código original: `refactorizacio.py` · Código refactorizado: `refactoritzat.py`

## Qué he hecho

### 1. Sustituir los números mágicos
He sacado todos los números fijos a constantes al principio del programa:

| Antes | Constante |
|---|---|
| `100` | `LIMITE_DESCUENTO_ALTO` |
| `0.9` | `1 - DESCUENTO_ALTO` (con `DESCUENTO_ALTO = 0.10`) |
| `50` | `LIMITE_DESCUENTO_BAJO` |
| `0.95` | `1 - DESCUENTO_BAJO` (con `DESCUENTO_BAJO = 0.05`) |
| `10` | `CANTIDAD_MINIMA` |
| `5` | `DESCUENTO_CANTIDAD` |
| `0.21` | `IVA` |
| `200` | `LIMITE_ENVIO_GRATIS` |
| `6.99` | `COSTE_ENVIO` |

### 2. Extraer métodos
| Función | Responsabilidad |
|---|---|
| `pedir_datos()` | Leer el precio y la cantidad |
| `calcular_subtotal()` | Precio × cantidad |
| `aplicar_descuento_por_importe()` | Descuento del 10 % o del 5 % |
| `aplicar_descuento_por_cantidad()` | Restar 5 € si se compran 10 o más unidades |
| `calcular_iva()` | Calcular el IVA |
| `calcular_envio()` | Decidir el coste del envío |
| `mostrar_resumen()` | Imprimir el resumen |
| `main()` | Llamar a las demás funciones en orden |

### 3. Mejorar la legibilidad
- Nombres descriptivos: en lugar de usar `total` para todo, ahora hay `subtotal`, `importe_con_descuento`, `importe_con_iva` y `total`. Cada variable significa una sola cosa.
- Sin código repetido: `precio * cantidad` se calculaba dos veces. Ahora se calcula una vez (`subtotal`) y se reutiliza.
- La línea de guiones está en la constante `SEPARADOR`.
- `main()` se lee como los pasos de la compra: datos → descuentos → IVA → envío → resumen.
- El programa hace exactamente lo mismo que el original.

## 4. Preguntas para reflexionar

**¿Por qué es mejor usar una constante IVA que escribir 0.21?**
Porque se entiende qué es, y si cambia solo hay que tocarlo en un sitio.

**¿Qué ventajas tiene dividir el programa en funciones?**
El código se lee mejor, se pueden reutilizar las funciones y probarlas por separado, y los errores se encuentran antes.

**¿Qué pasaría si el IVA cambiara al 22 %?**
Solo habría que cambiar una línea: `IVA = 0.22`.

**¿Qué función sería más fácil de probar individualmente?**
`calcular_iva()` o `calcular_envio()`, porque reciben un número y devuelven otro, sin `input()` ni `print()`.

**¿Crees que todas las funciones tienen una única responsabilidad?**
Sí, cada una hace una sola cosa. `main()` solo se encarga de llamar a las demás en orden.
