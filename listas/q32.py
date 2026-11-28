#Com a lista pronta [30.0, 75.5, 50.0, 120.0], mostre:

#quantos valores são maiores que 50
#o total de todos os valores
a = [30.0, 75.5, 50.0, 120.0]
cont = 0
soma = 0
for b in a:
    if b > 50:
        cont = cont + 1
    soma = soma + b
print(f"Quantidade de valores maiores que 50: {cont}\nO total de valores somados: {soma:.2f}")