#Degrau 1: Quebrar o nome
#Com nome = "marcelo arcoverde lima", use o .split() e mostre a lista que sai.

nome = "marcelo arcoverde lima"
lista_nome = nome.split(" ")
print(lista_nome)   #o split transforma uma string em uma lista

#Degrau 2: O último e o resto
#Com a lista do Degrau 1, mostre separados:

#o último nome (lima)
#todos os outros (['marcelo', 'arcoverde'])

print(lista_nome[-1])
print(lista_nome[0:2])

#Degrau 3: Conhecendo o join

#Rode e observe:
print(" ".join(["marcelo", "arcoverde"]))   #o join transforma uma lista em string
print("-".join(["a", "b", "c"]))            # transforma uma lista em string
print("".join(["a", "b", "c"]))

#print("-".join([1, 2, 3])) -> join é um método para strings e precisa que os elementos dentro da lista sejam strings

#Degrau 4: O resto em formato de título

#Com o resto do Degrau 2 (['marcelo', 'arcoverde']), monte o texto Marcelo Arcoverde.
print(" ".join(lista_nome[0:2]).title())

#Degrau 5: A citação completa
#Monte a primeira linha da saída: Citacao: LIMA, Marcelo Arcoverde.

print(f"Citacao: {lista_nome[-1].upper()}, {" ".join(lista_nome[0:2]).title()}")

#Degrau 6: As iniciais 

#Com ['marcelo', 'arcoverde', 'lima'], monte M.A.L.
lista_inicias = []
for c in lista_nome:
    lista_inicias.append(c[0])
print(f"{".".join(lista_inicias).upper()}.")

#quebrei essa questão em partes da lista de revisão que enviaram no grupo da minha sala, nada aqui tem autoria minha. Minha única autoria é de apenas cunho pedagógico disciplinar.
#Att: Victor Henrique Braga Poggi