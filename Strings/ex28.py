#Contar sem len
#Leia uma palavra e mostre quantos caracteres ela tem, sem usar len.
palavra = input("Digite uma palavra: ")
cont = 0
for c in palavra:
    cont+= 1
print(f"Ela possui {cont} caracteres.")