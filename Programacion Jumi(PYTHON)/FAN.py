tamano = 7
fila = tamano
columna = tamano 
def main():
    for f in range(fila):
            for c in range(columna):
                if (f == 0 or c == 0) or (f==2 ):
                # if (f == tamano - 1 or c == 0) or (f == c or f < c):
                    print("* ", end="")
                else:
                     print("  ", end="")
            print()
    print()
    print()
    print()
    for f in range(fila):
            for c in range(columna):
                if (f == 0 or c in (0,tamano-1)) or (f==2 ):
                # if (f == tamano - 1 or c == 0) or (f == c or f < c):
                    print("* ", end="")
                else:
                     print("  ", end="")
            print()    
    print()
    print()
    print()
    for f in range(fila):
            for c in range(columna):
                if (c in (0,tamano-1)) or (f == c):
                    print("* ", end="")
                else:
                     print("  ", end="")
            print()    
if __name__ == "__main__":
      main()