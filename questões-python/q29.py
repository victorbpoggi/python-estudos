#1: Ler 8 números pra uma lista
#Leia 8 inteiros (um por linha) e guarde numa lista. Mostre a lista no final.
#Percorra a lista e some os valores com um acumulador. #sem o sum.
#Contar sem len.No mesmo laço, conte quantos elementos a lista tem.

lst = []
for i in range(8):
    num = int(input())
    lst.append(num)
print(lst)
soma = 0
cont = 0
for c in lst:
    soma = soma + c
    cont = cont + 1
print(soma)
print(cont)