# Figura 01: Cuadrado relleno

def cuadrado_relleno(tamano):
    for f in range(tamano):
        for c in range(tamano):
            print("* ", end="")
        print()
    pass


def main():
    tamano = 5
    cuadrado_relleno(tamano)


if __name__ == "__main__":
    main()
