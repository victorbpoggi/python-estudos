#Leia um texto e conte quantos caracteres são dígitos (0 a 9).
#Com o mesmo texto, além de contar, some os dígitos. Para "a1b2c3", a soma é 6.
#Ainda com "a1b2c3", conte também os caracteres que não são dígitos (deve dar 3).
texto = input("Digite um texto: ")
cont = 0
soma=0
letras=0
for c in texto:
    if c.isdigit():
        cont= cont + 1
        soma = soma + int(c)
    else:
        letras = letras + 1
print(f"{cont} caracteres sao numericos")
print(f"Soma dos dígitos {soma}")
print(f"Caracteres que não são dígitos são: {letras}")