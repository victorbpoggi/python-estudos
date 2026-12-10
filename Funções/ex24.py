#Crie eh_par(n) que devolve True se n for par e False se não for.
#Crie contar_pares(lista) que devolve quantos números pares tem na lista.
def eh_par(n):
    if n % 2 == 0:
        return True
    return False

def contar_pares(lista):
    cont = 0
    for num in lista:
        if eh_par(num):
            cont+=1
    return cont
lst = [1,4,6,7,10]
print(contar_pares(lst))
    