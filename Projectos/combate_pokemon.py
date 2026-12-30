import random
pokemons = {"squirtle": {"damage":25,"health":100},
            "bulbasaur": {"damage":15,"health":200}}
running = True
ganador = 0
ataque = 0
def atacar(x,y):
    x = x - y
    if x < 0:
        return 0
    return x
def ataquerandom(x,y):
    x += 5
    y = x - 10
    numero = random.randint(y,x)
    return numero
def hidrobomba(x):
    numero = random.randint(1,2)
    if numero % 2 == 0:
        return x * 2
    else:
        return 0
while running:
    for pokemon in pokemons:
        print("Tenemos el pokemon llamado " + pokemon + " con vida " + str(pokemons[pokemon]["health"]) + " y con daño " + str(pokemons[pokemon]["damage"]))
    while (pokemons["bulbasaur"]["health"] > 0 and pokemons["squirtle"]["health"] > 0): 
        try:
            pregunta = int(input("Elige ataque (1 Placaje, 2 Hidrobomba): "))
        except ValueError:
            print("Ese ataque no existe")
            continue            
        if pregunta == 1:
            ataque = ataquerandom(pokemons["squirtle"]["damage"],0)
        elif pregunta == 2:
            ataque = ataquerandom(pokemons["squirtle"]["damage"],0)
            ataque = hidrobomba(ataque)
        else:
            print("Ese ataque no existe")
            continue
        if not ataque == 0:
            print("Squirtle quita ahora mismo " + str(ataque))
            pokemons["bulbasaur"]["health"] = atacar(pokemons["bulbasaur"]["health"],ataque)
        else: 
            print("Squirtle ha fallado")
        if pokemons["bulbasaur"]["health"] > 0:
            ataque = ataquerandom(pokemons["bulbasaur"]["damage"],0)
            print("Bulbasaur quita ahora mismo " + str(ataque))
            pokemons["squirtle"]["health"] = atacar(pokemons["squirtle"]["health"],ataque)
        print("Bulbasaur tiene " + str(pokemons["bulbasaur"]["health"]) + " vida ahora mismo")
        print("Squirtle tiene " + str(pokemons["squirtle"]["health"]) + " vida ahora mismo")
        if pokemons["squirtle"]["health"] <= 0:
            ganador = "Bulbasaur"
            running = False
            break
        if pokemons["bulbasaur"]["health"] <= 0:
            ganador = "Squirtle"
            running = False
            break
print("Ha ganado " + ganador)