#Contexto: Um sistema de verificação de bilhetes de loteria precisa verificar se uma dezena
#sorteada está presente na aposta do cliente, contabilizando sua frequência e índices.

#Enunciado: Escreva um programa que leia 10 números inteiros referente aos números
#jogados e armazene-os em uma lista. Em seguida, leia mais um número inteiro referente ao
#número sorteado. Percorrendo a lista com um laço, verifique se o número sorteado existe na
#lista, quantas vezes aparece e em quais posições (índices). ATENÇÃO: É PROIBIDO utilizar
#os métodos .count(), .index() e o operador de pertencimento in

#Entrada:
#10 números inteiros (vetor) seguidos por 1 número inteiro (alvo da busca).

#Saída:
#Se o número for encontrado: "Ocorrencias: C - Posicoes: P1 P2 ..."
#Se o número não for encontrado: "Numero nao encontrado"
#Exemplo de Entrada,Exemplo de Saída
#"5, 12, 7, 12, 3, 12, 9, 1, 4, 12 Alvo: 12",Ocorrencias: 4 - Posicoes: 1 3 5 9

lst = []
for i in range(10):
    numero = int(input())
    lst.append(numero)
num_sorteado = int(input())

lst_nova = []
for indice in range(len(lst)):
    if num_sorteado == lst[indice]:
        lst_nova.append(indice)
posicoes = ""
for c in lst_nova:
    posicoes = posicoes + str(c) + " "
posicoes = posicoes.strip()
if len(lst_nova) == 0:
    print("Numero nao encontrado")
else:
    print(f"Ocorrencias: {len(lst_nova)} - Posicoes: {posicoes}")

