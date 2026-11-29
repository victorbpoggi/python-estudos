#Um site cria o nome de usuário a partir do nome completo. Leia o nome e mostre o usuário sem espaços nas pontas, todo em minúsculo e com os espaços trocados por ponto. 
# Depois, leia uma letra e mostre quantas vezes ela aparece no nome, sem diferenciar maiúscula de minúscula.

#Entrada:
#Nome: "  Ana Maria SOUZA  "
#Letra: A
#Saída esperada:
#Usuário: ana.maria.souza
#Quantidade de "a": 5

nome = input("Digite o seu nome: ").strip().lower().replace(" ",".")
print(nome)

letra = input("Digite uma letra: ").lower().strip()
quantidade = nome.count(letra)
print(f"Usuário: {nome}")
print(f"Quantidade de {letra}: {quantidade}")



