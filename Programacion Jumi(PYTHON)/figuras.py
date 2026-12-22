def cuadrado_relleno(tamano):
    for f in range(tamano):
        for c in range(tamano):
            print("* ", end="")
        print()
    pass

def es_tapa(tamano,fila):
    return fila == 0 or fila == tamano - 1
def es_lateral(tamano,columna):
    return columna == 0 or columna == tamano - 1


def entero(fila,columna):
    return fila <= columna


def cuadrado_hueco(tamano):
    fila = tamano
    columna = tamano
    for f in range(tamano):
        for c in range(tamano):
            if es_tapa(tamano, f) or es_lateral(tamano,c): 
                print("* ", end="")
            else:
                print("  ", end="")
        print()
    pass
def triangulo_rectangulo(tamano):
    fila = tamano
    columna = tamano
    for f in range(tamano):
        for c in range(tamano):
            if f > c: 
                print("* ", end="")
            else:
                print("  ", end="")
        print()
    pass
def triangulo_rectangulo_hueco(tamano):
    fila = tamano
    columna = tamano
    for f in range(tamano):
        for c in range(tamano):
            if entero(c,f) == False: 
                print("* ", end="")
            else:
                print("  ", end="")
        print()
    pass
def main():
    while True:
        print()
        print("=== FIGURAS ===")
        print("1. Cuadrado relleno")
        print("2. Cuadrado hueco")
        print("3. Triangulo Rectangulo")
        print("4. Triangulo Rectangulo Hueco")
        print("0. Salir")
        opcion = input("¿Qué figura quieres? ")

        if opcion == "0":
            print("Adiós")
            break

        tamano = int(input("Tamaño: "))

        if opcion == "1":
            cuadrado_relleno(tamano)
        elif opcion == "2":
            cuadrado_hueco(tamano)
        elif opcion == "3":
            triangulo_rectangulo(tamano)
        elif opcion == "4":
            triangulo_rectangulo_hueco(tamano)
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()
