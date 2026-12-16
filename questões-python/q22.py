#3. Contador por grupo

#Leia N (quantidade de times). Pra cada time, leia a idade de 3 jogadores e mostre quantos são maiores de idade (18 ou mais).

#Entrada: 2 / 17 18 20 / 15 16 30
#Saída:
#Time 1: 2 maiores
#Time 2: 1 maiores
n = int(input())

for i in range(1, n + 1):
    cont = 0
    for j in range(3):
        idade = int(input())
        if idade >= 18:
            cont = cont + 1
    print(f"Time {i}: {cont} maiores")

