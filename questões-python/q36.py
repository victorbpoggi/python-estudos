#Montar a matriz lendo do usuário

#Leia 6 números e monte uma matriz 2x3 (2 linhas, 3 colunas). Mostre ela no final.
#Com m = [[10, 20, 30], [40, 50, 60]], mostre a soma de cada linha, sem sum():
#Soma de cada coluna, com a mesma m, mostre a soma de cada coluna:
matriz = []
for i in range(2):
    linha = []       #linha zera a cada volta do laço interno
    soma_linhas = 0
    for j in range(3):
        n = int(input())
        linha.append(n)
        soma_linhas = soma_linhas + n
    matriz.append(linha)

    print(f"linha {i}: {soma_linhas}")
print(matriz)

for j in range(3):  ## de fora: as COLUNAS
    soma_coluna = 0
    for i in range(2):   ## de dentro: as LINHAS (desce pela coluna)
        soma_coluna+=matriz[i][j]
    print(f'Coluna {j}: {soma_coluna}')