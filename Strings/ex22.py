#Contar espaços e vogais. Dado uma frase informada pelo usuário, conte:
#● quantos espaços em branco existem na frase.
#● quantas vezes aparecem as vogais a, e, i, o, u.
frase = input("Digite uma frase: ").lower()
cont = 0

for c in frase: 
    if c == "a" or c == "e" or c == "i" or c == "o" or c == "u":
        cont = cont + 1
print(f"As vogais aparecem {cont} vezes.")
print(f"Existem {frase.count(" ")} espaços vazios")

#fazendo com lista e count (melhor)
frase1 = input("Digite uma frase: ".lower())
vogais = []

for caractere in frase1:
    if caractere == "a" or caractere == "e" or caractere == "i" or caractere == "o" or caractere == "u":
        vogais.append(caractere)
print(f"a: {vogais.count("a")}, e: {vogais.count("e")}, i: {vogais.count("i")}, o: {vogais.count("o")} e u: {vogais.count("u")}")
print(f"Espaços vazios: {frase1.count(" ")}")