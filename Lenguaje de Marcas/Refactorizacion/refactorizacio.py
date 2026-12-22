
preu = float(input("Introdueix el preu del producte: "))
quantitat = int(input("Introdueix la quantitat: "))

total = preu * quantitat

if total >= 100:
    total = total * 0.9
elif total >= 50:
    total = total * 0.95

if quantitat >= 10:
    total = total - 5

iva = total * 0.21
total = total + iva

if total > 200:
    enviament = 0
else:
    enviament = 6.99

total = total + enviament

print("--------------------")
print("RESUM DE LA COMPRA")
print("--------------------")
print("Preu inicial:", preu * quantitat)
print("IVA:", iva)
print("Enviament:", enviament)
print("Total a pagar:", total)
