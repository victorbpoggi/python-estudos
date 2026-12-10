#Escreva uma função que receba uma string e uma lista. A função
#deve comparar a string passada com os elementos da lista, também passada como
#parâmetro. Retorne verdadeiro se a string for encontrada dentro da lista, e falso
#em caso contrário.
def comparar(string,lista):
    if string in lista:
        return True
    return False

lst = []
qnt = int(input("Digite a quantidade de elementos que devem ter dentro da lista: "))
for i in range(qnt):
    elementos = input("Digite os elementos (nomes) da lista: ")
    lst.append(elementos)

palavra = input("Digite uma palavra: ")
print(comparar(palavra,lst))