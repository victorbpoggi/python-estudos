#Com palavra = "banana", descubra qual letra vem primeiro no alfabeto e qual vem por último, sem min e max. Deve dar a e n.
palavra = "banana"
primeiro = palavra[0]
ultimo = palavra[0]

for i in range(len(palavra)):
    if palavra[i] < primeiro:
        primeiro = palavra[i]
    if palavra[i] > ultimo:
        ultimo = palavra[i]
print(f"Letra que vem primeiro: {primeiro}\nLetra que vem por último: {ultimo}")