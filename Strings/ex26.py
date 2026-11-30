#Leia uma palavra e monte uma string com um "_" para cada letra dela. Com "gato", deve dar "____".
animal = input("Digite um nome de um animal: ")
nova_palavra = ""
for letra in animal:
    nova_palavra = nova_palavra + "_"
print(f"[{nova_palavra}]")