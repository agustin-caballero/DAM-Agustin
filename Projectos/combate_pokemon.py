import random
pokemons = {"squirtle": {"damage":42,"health":100,"potions":3,"tipo":"agua"},
            "bulbasaur": {"damage":15,"health":200,"potions":4,"tipo":"planta"}}
def enseñar_pokemons(pokemona):
    for pokemon in pokemona:
        print("Tenemos el pokemon llamado " + str(pokemon) + " con vida " + str(pokemona[pokemon]["health"]) + " y con daño " + str(pokemona[pokemon]["damage"]) + " y tipo " + pokemona[pokemon]["tipo"])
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
def ganador(x): 
    print("Ha ganado " + str(x))
def main():
    ataque = 0
    enseñar_pokemons(pokemons)
    while (pokemons["bulbasaur"]["health"] > 0 and pokemons["squirtle"]["health"] > 0): 
        try:
            pregunta = int(input("Elige ataque (1 Placaje, 2 Hidrobomba, 3 Poción (quedan " + str(pokemons["squirtle"]["potions"]) + " )): "))
        except ValueError:
            print("Ese ataque no existe")
            continue            
        if pregunta == 1:
            ataque = ataquerandom(pokemons["squirtle"]["damage"],0)
        elif pregunta == 2:
            ataque = ataquerandom(pokemons["squirtle"]["damage"],0)
            ataque = hidrobomba(ataque)
        elif pregunta == 3: 
            if pokemons["squirtle"]["potions"] > 0:
                print("Squirtle se cura 40")
                pokemons["squirtle"]["health"] += 40
                pokemons["squirtle"]["potions"] -= 1
            else:
                print("No tienes pociones, no puedes usarlo")
                continue
            if pokemons["squirtle"]["health"] > 100:
                pokemons["squirtle"]["health"] = 100
            print("Squirtle tiene " + str(pokemons["squirtle"]["health"]) + " de vida ahora mismo")
        else:
            print("Ese ataque no existe")
            continue
        if pregunta in (1,2):
            if not ataque == 0:
                if pokemons["squirtle"]["tipo"] == "agua" and pregunta == 2:
                    ataque = ataque // 2
                    print("Squirtle quita ahora mismo " + str(ataque))
                    print("No es muy eficaz....")
                if pregunta == 1:
                    print("Squirtle quita ahora mismo " + str(ataque))
                pokemons["bulbasaur"]["health"] = atacar(pokemons["bulbasaur"]["health"],ataque)
            else: 
                print("Squirtle ha fallado")
        if pokemons["bulbasaur"]["health"] > 0 and pokemons["squirtle"]["tipo"] == "agua":
            print("Bulbasaur tiene de vida: " + str(pokemons["bulbasaur"]["health"]))
            if pokemons["bulbasaur"]["health"] < 50 and pokemons["bulbasaur"]["potions"] > 0:
                print("Bulbasaur se cura!")
                pokemons["bulbasaur"]["potions"] -= 1
                pokemons["bulbasaur"]["health"] += 40
                print("Bulbasaur tiene de vida ahora: " + str(pokemons["bulbasaur"]["health"]) + " y le quedan " + str(pokemons["bulbasaur"]["potions"]) + " pociones")
            else:
                print("Bulbasaur va a atacar!")
                ataque = ataquerandom(pokemons["bulbasaur"]["damage"],0) * 2
                print("Bulbasaur quita ahora mismo " + str(ataque))
                pokemons["squirtle"]["health"] = atacar(pokemons["squirtle"]["health"],ataque)
                print("Es super eficaz!")

        print("Bulbasaur tiene " + str(pokemons["bulbasaur"]["health"]) + " vida ahora mismo")
        print("Squirtle tiene " + str(pokemons["squirtle"]["health"]) + " vida ahora mismo")

        if pokemons["squirtle"]["health"] <= 0:
            ganador("Bulbasaur")
            break
        if pokemons["bulbasaur"]["health"] <= 0:
            ganador("Squirtle")
            break

if __name__ == "__main__":
    main()