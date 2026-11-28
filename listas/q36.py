## fixando q35.

#Com a lista notas = [8.5, 4.0, 9.0, 5.5, 3.0], mostre a posição e o valor das notas menores que 6.

#Saída esperada:

#Posição 1: 4.0
#Posição 3: 5.5
#Posição 4: 3.0
notas = [8.5,4.0,9.0,5.5,3.0]
for i in range(len(notas)):
    if notas[i] < 6:
        print(f"Posição {i}: {notas[i]}")

#Com a lista nums = [7, 10, 3, 4, 8, 1], mostre a posição e o valor dos números pares.

#Saída esperada:
#Posição 1: 10
#Posição 3: 4
#Posição 4: 8
nums = [7,10,3,4,8,1]
for i in range(len(nums)):
    if nums[i] % 2 == 0:
        print(f"Posição {i}: {nums[i]}")

#Com a lista vendas = [20, 50, 10, 40], calcule a média e mostre a posição e o valor das vendas acima da média.

#Saída esperada:
#Média: 30.0
#Posição 1: 50
#Posição 3: 40
vendas = [20,50,10,40]
media = (sum(vendas)/len(vendas))
print(f"Média: {media}")
cont = 0
for i in vendas:
    if i > media:
        print(f"Posição {cont}: {i}")
    cont = cont + 1
#com len agora:
vendas = [20,50,10,40]
media = (sum(vendas)/len(vendas))
print(f"Média: {media}")
for j in range(len(vendas)):
    if vendas[j] > media:
        print(f"Posição {j}: {vendas[j]}")