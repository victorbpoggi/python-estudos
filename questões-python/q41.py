#Contexto: Uma empresa de engenharia elétrica precisa calcular a conta de energia de canteiros de obra.

#Enunciado: Escreva uma função chamada calcular_conta(kwh, tarifa) que receba a
#quantidade de kWh consumidos (float) e o valor da tarifa por kWh (float) e retorne o valor total
#da conta acrescido de uma taxa fixa de iluminação pública de R$ 15.00. No programa principal,
#leia o consumo e a tarifa, chame a função e exiba o resultado formatado.

#Entrada:
#Dois números reais (kWh e tarifa).

#Saída:
#"Valor Final da Conta: R$ X.00"
#Exemplo de Entrada,Exemplo de Saída
#"250.0, 0.80",Valor Final da Conta: R$ 215.00

def calcular_conta(kwh, tarifa):
    valor_total = kwh*tarifa + 15
    return valor_total

consumo = float(input())
valor_tarifa = float(input())
print(f"Valor final da Conta: R$ {calcular_conta(consumo, valor_tarifa):.2f}")

