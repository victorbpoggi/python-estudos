#Leia uma palavra e mostre cada letra numa linha.
palavra = "pera"
for letra in palavra:
    print(letra)
#Leia uma frase e conte quantas letras "a" ela tem, sem usar count, só com for, if e contador.
frase = input("Digite uma frase: ").lower()
cont = 0
for i in frase:
    if i == "a":
        cont = cont + 1
print("Existem",cont,"letras a na frase.")

#Leia um texto e conte quantos caracteres são dígitos (0 a 9).

texto = input("Digite um texto: ")
cont = 0
for x in texto:
    if x.isdigit():
        cont = cont + 1
    print(f"{cont} caracteres são dígitos (0-9)")