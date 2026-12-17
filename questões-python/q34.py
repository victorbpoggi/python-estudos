#Contexto: A recepção de uma clínica médica faz a triagem diária da pressão arterial sistólica
#dos pacientes atendidos, separando-os em grupos de atenção primária e emergência.

#Enunciado: Escreva um programa que leia 8 valores inteiros referentes à pressão de 8
#pacientes e guarde-os na lista TODOS. Em seguida, utilizando uma nova estrutura de
#repetição, percorra a lista TODOS e insira as pressões maiores ou iguais a 140 na lista ALTA e
#as demais na lista NORMAL. Exiba as três listas na tela.

#Entrada:
#8 números inteiros.

#Saída:
#Linha 1: "TODOS: ..."
#Linha 2: "NORMAL: ..."
#Linha 3: "ALTA: ..."
#Exemplo de Entrada,Exemplo de Saída
#"120, 145, 130, 160, 118, 140, 125, 150","TODOS: 120, 145, 130, 160, 118, 140, 125, 150
#NORMAL: 120, 130, 118, 125 ALTA: 145, 160, 140, 150"
todos = []

for i in range(8):
    paciente_pressao = int(input())
    todos.append(paciente_pressao)
normal = []
alta = []   
for pressao in todos:
    if pressao >= 140:
        alta.append(pressao)
    else:
        normal.append(pressao)
Todos = ""
for c in todos:
    Todos = Todos + str(c) + ", "
Todos = Todos[0:-2]
Alta = ""
for n in alta:
    Alta += str(n) + ", "
Alta = Alta[0:-2]
Normal = ""
for num in normal:
    Normal += str(num) + ", "
Normal = Normal[0:-2]


print(f"TODOS: {Todos}")
print(f"NORMAL: {Normal}")
print(f"ALTA: {Alta}")
