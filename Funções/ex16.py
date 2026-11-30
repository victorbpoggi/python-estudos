#print vs return (o mais importante!)

#Refaça o exemplo de soma, mas agora somar(a, b) retorna a soma em vez de imprimir. No programa principal:
#1.guarde o resultado numa variável;
#2.imprima o dobro desse resultado.
def somar(a,b):
    return a+b

x = somar(2,2)
print(2*x)