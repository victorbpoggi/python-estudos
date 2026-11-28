#Uma loja anotou a quantidade de unidades em estoque de 5 produtos ao longo do dia, mas um dos valores foi digitado errado. Escreva um programa em Python que:

#Leia 5 valores inteiros e guarde-os em uma lista.

#Exiba a lista original na tela.

#Leia o índice que deve ser corrigido e valide se ele é válido usando while.

#Se o índice for válido, leia o novo valor, faça a substituição na lista e exiba a lista corrigida; se for inválido, mostre uma mensagem de aviso.

estoque = []
for i in range(5):
    valor = int(input("Digite a quantidade de unidades no estoque: "))
    estoque.append(valor)
print(f"Lista atualizada: {estoque}")
indice = int(input(f"Digite o índice que você deseja corrigir entre (0 e len(estoque) - 1): "))
while indice < 0 or indice > (len(estoque) - 1):
    print("Digite o valor do índice entre 0-4, por favor.")
    indice = int(input(f"Digite o índice que você deseja corrigir entre (0 e len(estoque) - 1): "))     #len(estoque) - 1 = 4
novo_valor = int(input("Digite a nova quantidade de unidades para ser corrigida no estoque: "))
while novo_valor < 0:
    print("Digite o valor inteiro e positivo.")
    novo_valor = int(input("Digite a nova quantidade de unidades para ser corrigida no estoque: "))
estoque[indice] = novo_valor
print(f"Lista atualizada: {estoque}")