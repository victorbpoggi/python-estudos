for i in range(1,3):
    for j in range(1,4):
        print(f"Turno {i} - Linha {j}")


soma = 0
for i in range(3):
    n = int(input())
    soma += n
print(soma)   

N = int(input())
for i in range(N):
    soma_turno = 0
    for j in range(3):
        num = int(input())
        soma_turno += num
    print(soma_turno)