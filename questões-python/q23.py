#Desenho com laço dependente (sem input)
#Usando dois for, desenhe:
#*
#**
#***
#****
for i in range(4):
    for j in range(i + 1):
        print("*", end = "")
    print()