casillas = [263, {"id": 1, "metadata": 0}]

for casilla in casillas:
    if isinstance(casilla, dict):
        casilla = casilla["id"]
    print(casilla)