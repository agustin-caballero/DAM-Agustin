import json

with open("items_mc.json") as f:
    lista_items_minecraft = json.load(f)
with open("recetas_mc.json") as q:
    todas_las_recetas = json.load(q)
nombre_por_id = {}

for x in lista_items_minecraft:
    nombre_por_id[x["id"]] = x["displayName"]
while True:
    try:
        pregunta = int(input("Que ID buscas? "))
    except (TypeError, ValueError):
        print("Di un numero")
        continue
    # Si el objeto existe, imprime su nombre
    if pregunta in nombre_por_id:
        print(nombre_por_id.get(pregunta))
        # Si el objeto tiene recetas
        if str(pregunta) in todas_las_recetas:
            for una_receta in todas_las_recetas[str(pregunta)]:
                contador = {}
                # Recorre la mesa fila a fila
                for fila_mesa in una_receta['inShape']:
                    # Recorre la fila casilla a casilla
                    for id_material in fila_mesa:
                        if isinstance(id_material, dict):
                            id_material = id_material["id"]
                        # Si la casilla no es un hueco
                        if id_material in nombre_por_id.keys():
                            if nombre_por_id[id_material] in contador:
                                contador[nombre_por_id[id_material]] += 1
                            else:
                                contador[nombre_por_id[id_material]] = 1
                for material_receta in contador:
                    print(f"{material_receta}: {contador[material_receta]}") 
        break
    else:
        print("Ese bloque no esta")
        break