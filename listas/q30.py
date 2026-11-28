#Peça um número ao usuário e mostre se ele é par ou ímpar.
num = int(input("Digite um número inteiro, vamos ver se ele é par ou ímpar! "))
if num % 2 == 0:
    print("Número é par!")
else:
    print("Número ímpar!")

#Com a lista [3, 8, 12, 5, 6, 1], conte quantos números são maiores que 5.

p = [3 ,8, 12 , 5, 6 , 1]
cont = 0
for i in p:
    if i > 5:
        cont+= 1
    
print(f"{cont} números são maiores que 5.")

#Com a mesma lista, mostre a soma só dos números menores que 6.
soma = 0
for x in p:
    if x < 6:
        soma = soma + x #a variável que percorre a lista que tem ser somada
print(f"Soma dos valores menores que 6: {soma}")