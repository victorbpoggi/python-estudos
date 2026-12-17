#Contexto: Uma concessionária de veículos possui 3 vendedores e acompanha as vendas
#realizadas por cada um deles ao longo das 4 semanas do mês.

#Enunciado: Escreva um programa que leia os valores de uma matriz de dimensões 3x4 (3
#linhas referentes aos vendedores e 4 colunas referentes às semanas). Após o preenchimento,
#exiba o total vendido por cada vendedor (soma de cada linha) e o total vendido em cada
#semana (soma de cada coluna). ATENÇÃO: É PROIBIDO utilizar a função sum().

#Entrada:
#12 números reais preenchendo a matriz linha por linha.

#Saída:
#Para cada vendedor (0 a 2): "Vendedor V: R$ X.00"
#Para cada semana (0 a 3): "Semana S: R$ Y.00"
#Exemplo de Entrada,Exemplo de Saída
#"Linha 0: 10, 20, 30, 40 Linha 1: 5, 15, 25, 35 Linha 2: 50, 50, 50, 50",Vendedor 0: R$ 100.00 /
#Vendedor 1: R$ 80.00 / Vendedor 2: R$ 200.00 Semana 0: R$ 65.00 / Semana 1: R$ 85.00 /
#Semana 2: R$ 105.00 / Semana 3: R$ 125.00
m = [] #--> [[10.0, 20.0, 30.0, 40.0], [5.0, 15.0, 25.0, 35.0], [50.0, 50.0, 50.0, 50.0]] 

#somando linhas
for i in range(3):
    linha = []
    soma_linha = 0
    for j in range(4):
        venda = float(input())
        soma_linha += venda
        linha.append(venda)
    m.append(linha)
    print(f"Vendedor {i}: R$ {soma_linha:.2f}")

#somando colundas
for j in range(4):
    soma_coluna = 0
    for i in range(3):
        soma_coluna += m[i][j]
    print(f"Semana {j}: R$ {soma_coluna:.2f}")


