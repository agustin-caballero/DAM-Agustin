import json

with open("items_mc.json") as f:
    recetas = json.load(f)
with open("recetas_mc.json") as q:
    crafteo = json.load(q)
recetasmc = {}
for x in recetas:
    recetasmc[x["id"]] = x["displayName"] 
while True: 
    try:
       pregunta = int(input("Que ID buscas? "))
    except(TypeError, ValueError):
        print("Di un numero")
        continue
    if pregunta in recetasmc:
        print(recetasmc.get(pregunta))
        if str(pregunta) in crafteo:
            for y in crafteo[str(pregunta)]:
                for i in y['inShape']:
                        for t in i:
                            if t in recetasmc.keys():
                                print(recetasmc.get(t))
        break
    else:
        print("Ese bloque no esta")
        break