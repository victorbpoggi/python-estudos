#Percorrer e classificar
#Com msg = "Oi 9!", percorra caractere por caractere e mostre o que cada um é:
msg = "Oi 9!"
maiusculo = 0
minusculo = 0
digito = 0
espaço = 0
simbolo = 0
for c in msg: 
    if c != c.lower():
        maiusculo += 1
    elif c != c.upper():
        minusculo += 1
    elif c.isdigit():
        digito += 1
    elif c == " ":
        espaço += 1
    else:
        simbolo += 1
print(f"Maiusculas: {maiusculo} - Minusculas: {minusculo} - Digitos: {digito} - Simbolos: {simbolo}")
if maiusculo > minusculo:
    print("ALERTA: TOM DE GRITO")
