#print vs return (o mais importante!)

#Refaça o exemplo de soma, mas agora somar(a, b) retorna a soma em vez de imprimir. No programa principal:
#1.guarde o resultado numa variável;
#2.imprima o dobro desse resultado.
#mas agora leia os dois números com input. Teste digitando 2.5 e 1.5.
def somar(a,b):
    return a+b


w = float(input())
d = float(input())
x = somar(w,d)
print(2*x)