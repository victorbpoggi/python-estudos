#Contexto: Uma fiscalização de transporte analisa o relatório de abastecimento de uma frota de
#caminhões. Cada linha da matriz representa um veículo e cada coluna o volume abastecido em
#um dia da semana (5 dias de operação)

#Enunciado: Escreva um programa que leia a quantidade de caminhões V. Para cada
#caminhão, leia o tipo de combustível (1 para Diesel, 2 para Gasolina) e os litros abastecidos em
#5 dias (preenchendo uma linha da matriz). Se o tipo de combustível for diferente de 1 ou 2,
#notifique "Tipo Invalido" e preencha a linha com zeros. Em seguida, calcule o total de litros de
#cada veículo. Se o caminhão for do tipo Diesel (1) E tiver abastecido mais de 500 litros no total,
#exiba "ALERTA: ALTO CONSUMO".

#Entrada:
#Número V de veículos. Para cada veículo: tipo de combustível e 5 inteiros (litros).

#Saída:
#Para cada caminhão: "Veiculo I: Total T litros" e, se aplicável, o alerta na linha seguinte.
#Exemplo de Entrada,Exemplo de Saída
#"Veículos: 2 V0: 1, 120 110 130 100 90 V1: 1, 150 120 130 110 100",Veiculo 0: Total 550 litros
#ALERTA: ALTO CONSUMO Veiculo 1: Total 610 litros ALERTA: ALTO CONSUMO

#linha -> veículo
#coluna -> volume abastecido
matriz = []
tipos = []
v = int(input())
for i in range(v):
    linha = []
    tipo = int(input())
    tipos.append(tipo)
    if tipo == 1 or tipo == 2:
        for j in range(5):
            litros = int(input())
            linha.append(litros)
    else:
        print("Tipo Invalido")
        for j in range(5):
            linha.append(0)
    matriz.append(linha)

for i in range(v):
    total_litros = 0
    for j in range(5):
        total_litros += matriz[i][j]
    print(f"Veiculo {i}: Total {total_litros} litros")
    if tipos[i] == 1 and total_litros > 500:
        print("ALERTA: ALTO CONSUMO")




