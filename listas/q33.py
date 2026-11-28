#Com a lista pronta [5, 12, 3, 8], crie uma lista vazia chamada copia e, percorrendo a original, coloque cada item nela. Mostre as duas no final.
a = [5,12,3,8]
copia = []
for i in a:
    copia.append(i)
print(f"Lista primária: {a}\nLista copiada: {copia}")