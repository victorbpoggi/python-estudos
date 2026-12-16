#Leia n (quantidade de alunos). Pra cada aluno, leia 2 notas e mostre a média dele.

# Entrada: 2 / 7 9 / 5 6
n = int(input())

for i in range(n):
    soma_notas = 0
    for j in range(2):
        nota = float(input())
        soma_notas += nota
    media = soma_notas / 2
    print(f"Aluno {i+1}: {media:.1f}")