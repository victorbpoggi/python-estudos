#Leia uma frase e conte quantos sinais de pontuação ! ? . , ela tem.
frase = input("Digite uma frase: ")
cont = 0
for c in frase:
    if c == "!" or c == "?" or c == "." or c == ",":
        cont = cont + 1
print(f"A frase possui {cont} sinais de pontuação.")