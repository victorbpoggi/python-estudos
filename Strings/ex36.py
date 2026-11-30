#Achar uma palavra
#Com texto = "banana" e busca = "na", mostre as posições onde "na" começa. Deve dar [2, 4].
#mostre também quantas vezes apareceu e, se não apareceu nenhuma, mostre A palavra não aparece.
texto = "banana"
busca = "na"
posições = []
for i in range(len(texto) - len(busca) + 1):
    if texto[i:i + len(busca)] == busca: 
        posições.append(i)
if len(posições) == 0:
    print("A palavra não aparece")
else:
    print("A palavra aparece" ,len(posições), "vezes")
    print(f"As posições são {posições}")
#[0:2] = ba
#[1:3] = an
#[2:4] = na (append)
#[3:5] = an
#[4:6] = na (append)