#Posições de uma letra

#Com palavra = "banana", mostre todas as posições onde aparece a letra "a". Deve dar [1, 3, 5].
palavra = "banana"
posições_a = []
for i in range(len(palavra)):
    if palavra[i] == "a":
        posições_a.append(i)
print(posições_a)
