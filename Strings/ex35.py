#Com texto = "banana", mostre todas as fatias de 2 letras, uma por linha, junto com a posição:
#0 - ba
#1 - an
#2 - na
#...
texto = "banana"
for i in range(len(texto) - 2 + 1): ## for i in range(6)
    print(f"{i} - {texto[i:i+2]}") ## i + n (n é o tamanho da fatia)
