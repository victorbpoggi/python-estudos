#Leia uma frase e conte maiúsculas, minúsculas e pontuações(!,?, .) num único for.
#  Depois, compare as maiúsculas com as minúsculas e, se tiver mais maiúsculas, mostre Mensagem em tom de grito .
#Teste com "OI, TUDO BEM?!": 9 maiúsculas, 0 minúsculas, 3 pontuações e deve aparecer a mensagem de grito.
frase = input("Digite uma frase: ")
maiusculas = 0
minusculas = 0
pontuações = 0
for c in frase:
    if c != c.lower():
        maiusculas += 1
    elif c != c.upper():
        minusculas += 1
    if c == "!" or c == "?" or c == "," or c == ".":
        pontuações += 1

print(f"{maiusculas} maiúsculas, {minusculas} minúsculas, {pontuações} pontuações")
if maiusculas > minusculas:
    print(f"{frase.upper()}")
elif maiusculas < minusculas:
    print(f"{frase.lower()}")

    
