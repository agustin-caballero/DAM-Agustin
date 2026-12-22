# Figura 03: Triángulo rectángulo (ángulo recto abajo a la izquierda), relleno

def diagonal(fila,columna):
    return fila == columna
def relleno(columna,fila):
    return columna == fila

def triangulo_rectangulo(tamano):
    fila = tamano
    columna = tamano
    for f in range(tamano):
        for c in range(tamano):
            if diagonal(f,c) or relleno(c,f): 
                print("* ", end="")
            else:
                print("  ", end="")
        print()
    pass


def main():
    tamano = 5
    triangulo_rectangulo(tamano)


if __name__ == "__main__":
    main()
