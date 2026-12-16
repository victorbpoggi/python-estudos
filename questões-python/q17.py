#Contexto: O centro de dados de uma empresa monitora a temperatura em graus Celsius de
#seus servidores. As medições são inseridas uma a uma até que o valor -99 seja digitado,
#indicando a interrupção da leitura (sentinela).
#Enunciado: Escreva um programa que leia temperaturas reais continuamente usando um laço
#while. A leitura deve ser encerrada quando a temperatura -99 for informada (este valor não
#deve entrar nos cálculos). O programa deve exibir quantas medições foram registradas, a
#média das temperaturas e um alerta "SUPERAQUECIMENTO" se a média for superior a
#45.0°C ou "NORMAL" caso contrário.
#Entrada:
#Uma sequência de números reais terminada pelo valor -99.
#Saída:
#A primeira linha deve exibir "Medicoes: K - Media: M", onde M tem 2 casas decimais. A
#segunda linha deve exibir o status ("SUPERAQUECIMENTO" ou "NORMAL"). Caso nenhuma
#medição seja realizada antes da sentinela, imprima "Nenhuma medicao registrada".
#Exemplo de Entrada,Exemplo de Saída
#"38.5, 42.0, 51.5, 48.0, -99",Medicoes: 4 - Media: 45.00 NORMAL
cont = 0
soma = 0
while True:
    temp = float(input())
    if temp == -99:
        break
    else:
        soma += temp
        cont += 1
if cont == 0:
    print("Nenhuma medicao registrada")
else:
    media = soma / cont
    if media > 45:
        print(f"Medicoes: {cont} - Media: {media:.2f}\nSUPERAQUECIMENTO")
    else: 
        print(f"Medicoes: {cont} - Media: {media:.2f}\nNORMAL")
