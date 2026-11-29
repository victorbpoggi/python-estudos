#Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços em branco.
#Teste o seu código com as seguintes frases:
##• A sacada da casa
#• arara
#• A torre da derrota
#• o lobo ama o bolo
#• Roma é amor
frase = input("Digite uma frase: ").lower().replace(" ","")
if frase == frase[::-1]:
    print("É um palíndromo")
else:
    print("Não é um palíndromo")