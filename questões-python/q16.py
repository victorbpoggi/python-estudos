#Enunciado: Escreva um programa em Python que leia o valor inicial (número inteiro), o valor
#máximo desejado (número inteiro) e o passo de incremento (número inteiro). Utilizando
#obrigatoriamente a estrutura for com o range() parametrizado, exiba a tabela de preços de cada
#nível de serviço. Ao final, informe a soma total de todos os níveis exibidos.
#Entrada:
#Três números inteiros, um por linha: o valor inicial, o valor final (inclusive, se atingido pelo
#passo) e o incremento.
#Saída:
#Para cada valor gerado pelo range, imprima a linha "Servico R$ X.00". Na última linha, imprima
#"Total acumulado: R$ Y.00".
#Exemplo de Entrada,Exemplo de Saída
#"30, 70, 10",Servico R$ 30.00 / Servico R$ 40.00 / Servico R$ 50.00 / Servico R$ 60.00 /
#Servico R$ 70.00 / Total acumulado: R$ 250.00
inicio = int(input())
maximo = int(input())
incremento = int(input())
total = 0
for i in range(inicio, maximo + 1, incremento):
    total = total + i
    print(f"Servico R$ {i:.2f}")
print(f"Total acumulado: R$ {total:.2f}")