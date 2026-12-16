#Vendas por dia + total geral

#Leia d (quantidade de dias). Pra cada dia, leia 4 vendas. Mostre o total de cada dia e, no final, o total de todos os dias.
#Entrada: 2 / 10 20 30 40 / 5 5 5 5
d = int(input())
soma_total = 0
for i in range(1, d + 1):
    soma_dia = 0
    for j in range(4):
        venda = int(input())
        soma_dia += venda
    soma_total += soma_dia
    print(f"Dia {i}: {soma_dia}")
print(f"Total geral: {soma_total}")
