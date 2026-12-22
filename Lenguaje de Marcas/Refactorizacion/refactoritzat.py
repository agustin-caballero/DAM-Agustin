LIMITE_DESCUENTO_ALTO = 100
DESCUENTO_ALTO = 0.10
LIMITE_DESCUENTO_BAJO = 50
DESCUENTO_BAJO = 0.05

CANTIDAD_MINIMA = 10
DESCUENTO_CANTIDAD = 5

IVA = 0.21

LIMITE_ENVIO_GRATIS = 200
COSTE_ENVIO = 6.99

SEPARADOR = "--------------------"


def pedir_datos():
    precio = float(input("Introduce el precio del producto: "))
    cantidad = int(input("Introduce la cantidad: "))
    return precio, cantidad


def calcular_subtotal(precio, cantidad):
    return precio * cantidad


def aplicar_descuento_por_importe(importe):
    if importe >= LIMITE_DESCUENTO_ALTO:
        return importe * (1 - DESCUENTO_ALTO)
    if importe >= LIMITE_DESCUENTO_BAJO:
        return importe * (1 - DESCUENTO_BAJO)
    return importe


def aplicar_descuento_por_cantidad(importe, cantidad):
    if cantidad >= CANTIDAD_MINIMA:
        return importe - DESCUENTO_CANTIDAD
    return importe


def calcular_iva(importe):
    return importe * IVA


def calcular_envio(importe_con_iva):
    if importe_con_iva > LIMITE_ENVIO_GRATIS:
        return 0
    return COSTE_ENVIO


def mostrar_resumen(subtotal, iva, envio, total):
    print(SEPARADOR)
    print("RESUMEN DE LA COMPRA")
    print(SEPARADOR)
    print("Precio inicial:", subtotal)
    print("IVA:", iva)
    print("Envío:", envio)
    print("Total a pagar:", total)


def main():
    precio, cantidad = pedir_datos()

    subtotal = calcular_subtotal(precio, cantidad)
    importe_con_descuento = aplicar_descuento_por_importe(subtotal)
    importe_con_descuento = aplicar_descuento_por_cantidad(importe_con_descuento, cantidad)

    iva = calcular_iva(importe_con_descuento)
    importe_con_iva = importe_con_descuento + iva

    envio = calcular_envio(importe_con_iva)
    total = importe_con_iva + envio

    mostrar_resumen(subtotal, iva, envio, total)


if __name__ == "__main__":
    main()
