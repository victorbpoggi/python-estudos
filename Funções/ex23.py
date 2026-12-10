#Função sem parâmetro
#Crie a função linha() que mostra -------------------- (20 tracinhos). Chame ela 3 vezes.
def linha():
    print("-"*20)

linha()
linha()
linha()

#Parâmetro e return
#Crie a função dobro(n) que devolve o dobro de n. Depois, fora da função, mostre dobro(7).
def dobro(n):
    return 2*n

dobro_n = dobro(10)
print(dobro_n)

#Dois parâmetros
#Crie maior(a, b) que devolve o maior dos dois números, sem usar max.
def maior(a, b):
    if a > b:
        return a
    return b

print(maior(4, 10))
print(maior(0.5, 1))
