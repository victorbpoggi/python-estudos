#Somando valores dentro da lista e encontrando a posição do valor
def soma(L):
    total=0
    for i in range(len(L)):
        total+=L[i]
    return total
def pesquisa(lista, valor):
    if valor in lista:
        return lista.index(valor)
    return None

L=[1,7,2,9,15]
print(soma(L)) 
print(soma([7, 9, 12, 3, 100, 20, 4]))
print(pesquisa(L,15))
print(pesquisa(L,-1))