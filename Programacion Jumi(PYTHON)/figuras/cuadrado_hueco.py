# Figura 02: Cuadrado hueco

def es_tapa(tamano,fila):
    return fila == 0 or fila == tamano - 1
def es_lateral(tamano,columna):
    return columna == 0 or columna == tamano - 1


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


def main():
    tamano = 5
    cuadrado_hueco(tamano)


if __name__ == "__main__":
    main()
