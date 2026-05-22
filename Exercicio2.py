salario = float(input("Digite quanto de salário o funcionário recebe: "))
genero = str(input("Qual o gênero do funcionário? "))
anos = int(input("Digite há quantos anos o funcionário trabalha: "))

if genero == "mulher":
    if anos < 5:
        salarionovo = (salario * 0.04) + salario
        print(f"Seu novo salario será R$ {salarionovo}")

    elif anos <= 10:
        salarionovo2 = (salario * 0.07) + salario
        print(f"Seu novo salario será R$ {salarionovo2}")

    elif anos <= 20:
        salarionovo3 = (salario * 0.12) + salario
        print(f"Seu novo salario será R$ {salarionovo3}")

    else:
        salarionovo4 = (salario * 0.23) + salario
        print(f"Seu novo salario será R$ {salarionovo4}")

if genero == "homem":
    if anos < 5:
        salarionovo = (salario * 0.03) + salario
        print(f"Seu novo salario será R$ {salarionovo}")

    elif anos <= 15:
        salarionovo2 = (salario * 0.08) + salario
        print(f"Seu novo salario será R$ {salarionovo2}")

    elif anos <= 30:
        salarionovo3 = (salario * 0.14) + salario
        print(f"Seu novo salario será R$ {salarionovo3}")

    else:
        salarionovo4 = (salario * 0.25) + salario
        print(f"Seu novo salario será R$ {salarionovo4}")