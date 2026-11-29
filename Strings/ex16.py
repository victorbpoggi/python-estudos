#Exercício para resolveres
#Uma loja online quer criar um código de produto amigável (identificador) a partir do nome do item. Escreve um programa em Python que:

#Leia o nome de um produto (pode ter espaços no início ou no fim, e letras maiúsculas/minúsculas).

#Exiba o identificador sem espaços nas extremidades, todo em minúsculas e com cada espaço trocado por underscore (_).

#Em seguida, leia uma letra ou palavra e mostre quantas vezes ela aparece no nome original do produto, sem diferenciar maiúsculas de minúsculas.
nome = input("Digite o nome do produto: ").strip().lower()
print(nome)

palavra = input("Digite uma palavra: ").strip().lower()
quantidade = nome.count(palavra)
print(f"{palavra} aparece {quantidade} vezes em {nome}.")