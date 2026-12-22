# Figura 04: Triángulo rectángulo (ángulo recto abajo a la izquierda), hueco

def diagonal(fila,columna):
    return fila == columna
def lado(columna):
    return columna == 0
def tapa(fila,tamano):
    return fila == tamano - 1 
def triangulo_rectangulo_hueco(tamano):
    fila = tamano
    columna = tamano
    for f in range(tamano):
        for c in range(tamano):
            if diagonal(f,c) or lado(c) or tapa(f,tamano): 
                print("* ", end="")
            else:
                print("  ", end="")
        print()
    pass


def main():
    tamano = 5
    triangulo_rectangulo_hueco(tamano)


if __name__ == "__main__":
    main()
