#Use palavra = "banana" e oculta = "______". Leia uma letra e monte uma nova string assim:
# em cada posição, se a letra da palavra for igual ao palpite, 
# coloca a letra; senão, coloca o que já estava em oculta naquela posição. Com "a", deve dar "_a_a_a".

#Ainda nessa questão, mostre em quais posições a letra foi encontrada. Se não foi encontrada em nenhuma, mostre Você errou!.
palavra = "banana"
oculta = "______"
letra = input("Digite uma letra: ").lower()
nova_palavra = ""
posições_encontradas = []
for i in range(len(palavra)):
    if palavra[i] == letra:
        nova_palavra+=palavra[i]
        posições_encontradas.append(i)
    else:
        nova_palavra+=oculta[i]
if len(posições_encontradas) == 0:
    print("Você errou!")
else:
 print(f"posições que as letras foram encontradas: {posições_encontradas}")
print(nova_palavra)