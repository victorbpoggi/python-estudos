#Crie filtrar_maiores(lista, limite) que devolve uma nova lista só com os números maiores que limite.
#filtrar_maiores([3, 8, 1, 12, 5], 4) → deve dar [8, 12, 5]

def filtrar_maiores(lista, limite):
    nova_lista = []
    for i in range(len(lista)):
        if lista[i] > limite:
            nova_lista.append(lista[i])
    return nova_lista

print(filtrar_maiores([3,8,1,12,5], 4))
