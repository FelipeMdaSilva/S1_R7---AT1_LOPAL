carro_alugado = str(input("Você alugou carro popular ou luxo? "))
dias = int(input("Digite quantos dias você utilizou o carro: "))
kms = float(input("Digite quantos kms você andou com o carro: "))
popularate100km = 0.2 * kms + 90 * dias
popularmaisde100km = 0.1 * kms + 90 * dias
luxoate200km = 0.3 * kms + 150 * dias
luxomaisde200km = 0.25 * kms + 150 * dias
if carro_alugado == "popular":
    if kms <= 100:
        print(f"Você irá pagar R${popularate100km}")
    else:
        print(f"Você irá pagar R${popularmaisde100km}")
if carro_alugado == "luxo":
    if kms <= 200:
        print(f"Você irá pagar R${luxoate200km}")
    else:
        print(f"Você irá pagar R${luxomaisde200km}")