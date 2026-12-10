#Crie contar_vogais(texto) que devolve quantas vogais o texto tem, sem ligar pra maiúscula ou minúscula.
def contar_vogais(texto):
    cont = 0
    for c in texto.lower():
        if c == "a" or c == "e" or c == "i" or c == "o" or c == "u":
            cont = cont + 1
    return cont

print(contar_vogais("programar"))