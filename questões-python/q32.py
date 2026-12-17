#1: Ler 10 números + o alvo
#Leia 10 inteiros pra uma lista e, depois, mais um inteiro (o alvo).
#Percorra a lista e guarde numa lista nova as posições onde o alvo aparece. Sem in, count e index. (achar posições)

lst = []
for i in range(10):
    n = int(input())
    lst.append(n)

n_sorteado = int(input())
lst_nova = []

for c in range(len(lst)):
    if n_sorteado == lst[c]:
        lst_nova.append(c)

posicoes = ""
for n in lst_nova:
    posicoes = posicoes + str(n) + " "
posicoes = posicoes.strip()

if len(lst_nova) == 0:
    print("Numero nao encontrado")
else:
    print(f"Ocorrencias: {len(lst_nova)} - Posicoes: {posicoes}")