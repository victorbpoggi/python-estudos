#Leia 4 números do usuário e guarde numa lista. Depois, 
#num segundo laço, percorra a lista e conte quantos são pares.

numeros = []
cont = 0
for i in range(4):
    numero = int(input(f"Digite o número {i+1}: "))
    numeros.append(numero)
for a in numeros:
    if a % 2 == 0:
        cont = cont + 1
print(f"{cont} números são pares.")