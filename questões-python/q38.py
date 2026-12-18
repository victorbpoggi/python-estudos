matriz = []

for i in range(4):
    setor = []
    for j in range(4):
        umidade = int(input())
        setor.append(umidade)
    matriz.append(setor)

for i in range(4):
    soma_setor = 0
    for j in range(4):
        soma_setor += matriz[i][j]
    media = soma_setor / 4
    if media < 40:
        print(f"Setor {i}: Media {media:.2f} - SECO")
    elif media <= 70:
        print(f"Setor {i}: Media {media:.2f} - IDEAL")
    else:
        print(f"Setor {i}: Media {media:.2f} - ENCHARCADO")
## Soma da diagonal principal (i == j)
diagonal = 0
for i in range(4):
    diagonal = diagonal + matriz[i][i]
print(f"Soma Diagonal Principal: {diagonal}")