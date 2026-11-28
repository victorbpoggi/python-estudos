#Com a lista pronta [4, 7, 2, 9, 5], percorra com um for e conte quantos itens ela tem sem usar len.
a = [4, 7, 2 ,9, 6]
cont = 0
for item in a:
    cont+=1
print(f"Quantidade de itens: {cont}")

#Contando frutas em uma lista
#Com a lista frutas = ["maçã", "banana", "uva", "manga"], use um for para contar quantas frutas existem na lista sem usar len() e exiba o total no final.
frutas = ["maçã", "banana", "uva", "manga"]
cont = 0
for fruta in frutas:
    cont+=1
print(f"Existem {cont} frutas na lista.")

#Crie a lista tarefas = ["estudar", "treinar", "ler", "mercado", "revisar", "dormir"]. 
#Percorra com um for usando uma variável contadora começando em 0 e mostre quantas tarefas há no total.
tarefas = ["Estudar", "treinar", "ler", "mercado", "revisar", "dormir"]
cont = 0
for tarefa in tarefas:
    cont = cont + 1
print(f"Existem {cont} tarefas a serem feitas.")

#Contando temperaturas registradas
#Com a lista temperaturas = [28.5, 30.0, 27.8, 29.2, 31.1], conte com um for quantos registros existem na lista sem usar len()
#e imprima uma mensagem como Total de registros: 5.
temperaturas = [28.5, 30.0, 27.8, 29.2, 31.1]
cont = 0
for temperatura in temperaturas:
    cont +=1 
print(f"Existem {cont} temperaturas dentro da lista")