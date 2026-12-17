#Maior e menor sem max e min

#Ainda no mesmo laço, ache o maior e o menor.
lst = []

for i in range(8):
    num = int(input())
    lst.append(num)
maior = lst[0]
menor = lst[0]
soma = 0
cont = 0
for n in lst:
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    soma = soma + n
    cont = cont + 1
media = soma / cont
print(f"Maior: {maior}\nMenor: {menor}\nMedia: {media:.2f}")