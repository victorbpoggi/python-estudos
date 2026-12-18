#0: Validar o tipo
#1.Leia um número (o tipo). Se não for 1 nem 2, mostre Tipo Invalido.
#2.Uma linha de zeros. Monte uma lista com 5 zeros usando um laço.
#3Leia o tipo e depois os 5 litros, montando a linha. Se o tipo for inválido, a linha vira zeros.
#4.Leia V e faça o 3 pra cada caminhão, montando a matriz. Guarde também os tipos numa lista separada (você vai precisar deles depois!).
#5 Total e alerta Num segundo laço, some a linha de cada caminhão e mostre: Veiculo 0: Total 550 litros
#E, se for Diesel E tiver mais de 500 litros, mostre na linha seguinte:
#ALERTA: ALTO CONSUMO
matriz = []
tipos = []
v = int(input())
for i in range(v):
    tipo = int(input())
    linha = []
    if tipo == 1 or tipo == 2:
        for j in range(5):
            linha.append(int(input()))
    else:
        print("Tipo Invalido")
        for j in range(5):
            input()
            linha.append(0)
    matriz.append(linha)
    tipos.append(tipo)
    
for i in range(v):
    soma = 0
    for j in range(5):
        soma += matriz[i][j]

    print(f"Veiculo {i}: Total {soma} litros")
    if tipos[i] == 1 and soma > 500:
        print("ALERTA: ALTO CONSUMO")


