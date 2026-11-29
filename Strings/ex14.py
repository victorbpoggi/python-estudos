#Com frase = "eu gosto de café", troque todos os espaços por _ e mostre eu_gosto_de_café.
frase = "eu gosto de café"
print(frase.replace(" ", "_"))

#Com frase = "o rato roeu a roupa do rei", mostre quantas vezes a letra "r" aparece. Depois, quantas vezes "ro" aparece.
frase1 = "o rato roeu a roupa do rei"
print(frase1.count("r"))

#Com frase = "Python é legal. Eu amo PYTHON e python!", conte quantas vezes "python" aparece. O resultado certo é 3.
frase2 = "Python é legal. Eu amo PYTHON e python!"
frase_limpa = frase2.lower()
print(frase_limpa.strip().count("python"))
print(frase_limpa.capitalize())