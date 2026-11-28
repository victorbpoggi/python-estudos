#Com a lista [40, 15, 70, 25], mostre assim:

#Posição 0: 40
#Posição 1: 15
#...

#Com a mesma lista, mostre posição e valor só dos itens maiores que 30


x = [40,15,70,25]
cont = 0
for i in x:
    
    cont = cont + 1
    print(f"Posição {cont}: {i}")

x = [40,15,70,25]

cont = 0
for a in x:
    if a > 30:
        print(f"Posição {cont}: {a}")
    cont = cont + 1

#resolvendo com len, mostrando a posição e valor só dos itens maiores que 30.
for q in range(len(x)):
    if x[q] > 30:
        print(f"Posição {q}: {x[q]}")