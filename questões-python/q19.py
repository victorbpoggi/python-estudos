n = int(input())
soma_total = 0
for i in range(n):
    soma_turno = 0
    for j in range(3):
        num = int(input())
        soma_turno += num
    soma_total += soma_turno
    print(soma_turno)

print(soma_total)