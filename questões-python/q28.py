#Contexto: Um filtro de moderação de conteúdo analisa mensagens de texto em redes sociais
#para avaliar a presença de digitação em caixa alta (grito) e números de telefone camuflados.

#Enunciado: Escreva um programa que leia uma mensagem de texto e, percorrendo-a
#caractere por caractere, conte e exiba: a quantidade de letras maiúsculas, a quantidade de
#letras minúsculas, a quantidade de dígitos numéricos e a quantidade de caracteres de
#pontuação ou símbolos (qualquer caractere que não seja letra nem número nem espaço). Ao
#final, se a quantidade de letras maiúsculas for maior do que a de minúsculas, exiba "ALERTA: TOM DE GRITO".

#Entrada: Uma linha contendo a mensagem de texto.

#Saída:
#Primeira linha: "Maiusculas: A - Minusculas: B - Digitos: C - Simbolos: D".
#Segunda linha (condicional): "ALERTA: TOM DE GRITO" se a condição for satisfeita.
#Exemplo de Entrada,Exemplo de Saída
#PROMOCAO IMPERDIVEL! Ligue 9900!!,Maiusculas: 18 - Minusculas: 0 - Digitos: 4 - Simbolos: 3 ALERTA: TOM DE GRITO
mensagem = input().strip()
maiusculo = 0
minusculo = 0
digitos = 0
simbolos = 0
for c in mensagem:
    if c != c.upper():
        minusculo += 1
    elif c != c.lower():
        maiusculo += 1
    elif c.isdigit():
        digitos += 1
    elif c == " ":
        pass
    else:
        simbolos += 1
print(f"Maiusculas: {maiusculo} - Minusculas: {minusculo} - Digitos: {digitos} - Simbolos: {simbolos} ")
if maiusculo > minusculo:
    print("ALERTA: TOM DE GRITO")
