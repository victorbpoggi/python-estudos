#Com "ABCDEF", monte duas strings no mesmo laço: uma com as posições pares ("ACE")
#e outra com as ímpares ("BDF"). Depois mostre as duas coladas: "ACEBDF".
palavra = input("Digite uma palavra: ").upper()
letras_pares = ""
letras_impares = ""
for i in range(len(palavra)):
    if i % 2 == 0:
        letras_pares = letras_pares + palavra[i]
    else:
        letras_impares = letras_impares + palavra[i]
print(letras_pares)
print(letras_impares)
print(f"{letras_pares}{letras_impares}")

