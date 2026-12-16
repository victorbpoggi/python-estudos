#Enunciado: Escreva um programa que leia um número inteiro N (quantidade de turnos). Em
#seguida, para cada turno de 1 a N, leia a quantidade de peças produzidas em cada uma das 3
#linhas de montagem. Ao final de cada turno, exiba a produção acumulada daquele turno. No
#encerramento da execução, exiba a produção total da fábrica.
#Entrada:
#A primeira linha contém um número inteiro N. As linhas seguintes contêm 3 inteiros para cada
#turno (totalizando 3 * N inteiros).
#Saída:
#Para cada turno, imprima "Turno T: X pecas". Na linha final, imprima "Producao Geral: Y
#pecas".
#Exemplo de Entrada,Exemplo de Saída
#2 (turnos) Turno 1: 100, 150, 120 Turno 2: 80, 90, 110",Turno 1: 370 pecas Turno 2: 280 pecas
#Producao Geral: 650 pecas

n = int(input()) 
soma_total = 0
for turno in range(1, n + 1):
    soma_pecas_turno = 0
    for linha in range(3):
        qnt_pecas_turno = int(input())
        soma_pecas_turno += qnt_pecas_turno
    soma_total += soma_pecas_turno
    print(f"Turno {turno}: {soma_pecas_turno} pecas")
print(f"Producao Geral: {soma_total} pecas")

