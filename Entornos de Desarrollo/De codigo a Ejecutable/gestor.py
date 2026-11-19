nota1 = int(input("Dime tu primera nota"))
nota2 = int(input("Dime tu segunda nota"))
nota3 = int(input("Dime tu tercera nota"))

medianotas = (nota1 + nota2 + nota3) / 3

if medianotas >= 5:
    print("Has Aprobado")
else:
    print("Has suspendido")