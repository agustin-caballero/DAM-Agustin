bloques = {"Cofre" : [("Madera",8)],
            "Pico de Madera" : [("Madera",3),("Palo",2)]
            }
def main():
    while True:
        pregunta = input("Que bloque quieres craftear? ")
        if pregunta in bloques:
            while True:
                try:
                    cantidad = int(input("Cuantos? "))
                    if cantidad <= 0:
                        print("Escribe un numero positivo/mayor")
                    else:
                        break
                except(TypeError, ValueError):
                    print("Escribe un numero")
                    continue
            print("Para " + str(cantidad) + " " +  str(pregunta) + " necesitas: ")
            for x in bloques[pregunta]:
                print(str((x[1] * cantidad)) + " " + str(x[0]))
            break
            
        else:
            print("No hay ese bloque, hay estos disponibles: ")
            for x in bloques:
                print(x)
            continue
if __name__ == "__main__":
    main()