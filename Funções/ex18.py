#// e % dentro de uma função

#Crie converter_minutos(total) que recebe um total de minutos e retorna quantas horas inteiras cabem ali. Exemplo: 125 minutos → retorna 2.
def converter_minutos(total):
    
    return total // 60

minutos = int(input("Digite os minutos que querem ser convertidos: "))
horas = converter_minutos(minutos)
print(horas)