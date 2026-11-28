#Com a lista [5, 12, 3, 8, 15, 1], crie a lista grandes só com os números maiores ou iguais a 8.
#Com a mesma lista, separe em grandes (≥ 8) e pequenos (o resto). Mostre as três listas.
x = [5,12,3,8,15,1]
grandes = []
pequenos = []
for i in x:
    if i >= 8:
        grandes.append(i)
    else:
        pequenos.append(i)
print(f"Lista inicial: {x}")
print(f"Números maiores ou igual a 8: {grandes}\nResto: {pequenos}")