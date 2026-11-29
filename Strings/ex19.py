#Maiúscula ou minúscula?

#Leia uma palavra e mostre, para cada letra, se ela é maiúscula ou minúscula.
palavra = input(f"Digite uma palavra: ")
for letra in palavra:
    if letra != letra.upper():
        print(f"A letra {letra} é minúscula")
    elif letra != letra.lower():
        print(f"A letra {letra} é maiúscula")
else:
    print("Dígitos entre (0-9) não são palavras..")
    
