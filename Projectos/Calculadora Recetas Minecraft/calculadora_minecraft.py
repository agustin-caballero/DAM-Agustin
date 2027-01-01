import json

with open("recetas.json") as f:
    recetas = json.load(f)

def main():
    while True:
        pregunta = input("Que bloque quieres craftear? ")
        if pregunta in recetas:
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
            for x in recetas[pregunta]:
                print(str((x[1] * cantidad)) + " " + str(x[0]))
            break
            
        else:
            print("No hay ese bloque, hay estos disponibles: ")
            for x in recetas:
                print(x)
            continue
if __name__ == "__main__":
    main()