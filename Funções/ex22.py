#Cálculo do fatorial
def fatorial(n):
    fat = 1
    while n>1:  
        fat *= n
        n-=1
    return fat

num = int(input("Digite um número inteiro: "))
resultado_fatorial = fatorial(num)
print(f"O valor da fatorial do número {num} é: {resultado_fatorial}")