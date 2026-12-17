#1: Pegar uma letra
#Com codigo = "XBC-4582-Z", mostre a primeira letra e a última.
#Fatiar o meio, Mostre só os 4 dígitos (4582)
#Mostre o código de trás pra frente (Z-2854-CBX).
#Tudo menos a primeira letra. Mostre o código sem a primeira letra (BC-4582-Z).
#Trocar a primeira letra, você monta uma string nova: a letra nova + o resto
codigo = "XBC-4582-Z"
print(codigo[0])
print(codigo[-1])
print(codigo[0:3])
print(codigo[4:8])
print(codigo[::-1])
print(codigo[1:])
codigo = "A" + codigo[1:]
print(codigo)