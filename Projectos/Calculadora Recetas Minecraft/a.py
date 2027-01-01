import json

with open("recetas.json") as f:
    nombre = json.load(f)
for nombres in nombre:
    print(nombres[54])
    print(nombres[2256])