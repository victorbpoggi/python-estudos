#Leia uma palavra e, percorrendo ela, monte uma nova string com as mesmas letras. 
#Mostre a nova no final.
palavra = input("Digite uma palavra: ")

nova_palavra = ""
for c in palavra:
    nova_palavra = nova_palavra + c
print(nova_palavra)

#Leia uma palavra e mostre cada letra junto com a posição dela:
comida = input("Digite uma comida: ")
cont = 0
for c in comida:
    print(f"{cont} - {c}")
    cont = cont + 1
#com range(len):
cidade = input("Digite o nome de uma cidade: ")
for i in range(len(cidade)):
    print(f"{i} - {cidade[i]}")