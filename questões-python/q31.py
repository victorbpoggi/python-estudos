#Contexto: Em um curso de introdução à programação, o professor exige que os alunos
#desenvolvam algoritmos fundamentais de busca de valores extremos e cálculo de estatísticas
#sem depender de abstrações prontas da linguagem.

#Enunciado: Escreva um programa que leia 8 números inteiros e os armazene em uma lista.
#Percorrendo a lista com uma estrutura de repetição, encontre o maior valor, o menor valor e a
#média aritmética dos elementos. ATENÇÃO: É ESTRITAMENTE PROIBIDO utilizar as
#funções nativas max(), min(), sum() e len().

#Entrada:
#8 números inteiros, digitados um por linha.

#Saída:
#Três linhas: "Maior: X", "Menor: Y" e "Media: M" (com M formatado com 2 casas decimais).
#Exemplo de Entrada,Exemplo de Saída
#15, 8, 23, 42, 4, 16, 8, 10",Maior: 42 Menor: 4 Media: 15.75
lst = []
for i in range(8):
    num = int(input())
    lst.append(num)
maior = lst[0]
menor = lst[0]
soma = 0
cont = 0
for c in lst:
    if c > maior:
        maior = c
    if c < menor:
        menor = c
    soma = soma + c
    cont = cont + 1
media = soma / cont
print(f"Maior: {maior}\nMenor: {menor}\nMedia: {media:.2f}")
