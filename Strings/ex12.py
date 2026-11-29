#Com texto = "ABCDEFGH", mostre:

# 3 primeiras letras (ABC)
# letras do meio DEF
texto = "ABCDEFGH"
print(f"3 primeiras letras ({texto[0:3]})\nletras do meio {texto[3:6]}")

#Com o mesmo texto, mostre:

#tudo a partir da posição 5 (FGH)
#tudo até a posição 4, sem incluir ela (ABCD)
print(f"{texto[5:]}\n{texto[:4]}")

#Mostre "ABCDEFGH" invertido (HGFEDCBA).
print(f"{texto[::-1]}")