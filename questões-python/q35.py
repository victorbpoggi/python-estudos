#O que é uma matriz -> Listas de Listas
#Cria essa matriz no código e mostra os valores pedidos:
#Mostre: a matriz inteira, a linha 1 inteira, e o número 60.
m = [[10,20,30], [40,50,60]]
#print(m)
#print(m[1])
#print(m[1][2])

#Percorrer a matriz inteira
#Com a mesma m, mostre todos os números, um por linha, com a posição:
for i in range(2):
    for j in range(3):
        print(m[i][j])
