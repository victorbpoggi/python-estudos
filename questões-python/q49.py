#Faça um programa para cadastrar N pessoas. O usuário deverá informar o valor de
#N nomes, N sobrenomes e N idades, em três listas.

#Um arquivo deve ser gerado.

#A primeira linha deve informar quantas pessoas estão cadastradas.

#A partir da segunda linha do arquivo, deverá conter o nome completo e a idade da
#pessoa.

#O exemplo de saída é a forma como deve ser escrito no arquivo e exibido no print.

n = int(input())
nomes = []
sobrenomes = []
idades = []

for i in range(n):
    nome = input().title().strip()
    sobrenome = input().title().strip()
    idade = int(input())
    nomes.append(nome)
    sobrenomes.append(sobrenome)
    idades.append(idade)

file = open("Cadastro.txt", "w",encoding= "utf8")
file.write(f"Foram cadastradas {n} pessoas\n")
for i in range(n):
    file.write(f"Nome completo: {nomes[i]} {sobrenomes[i]} | idade: {idades[i]}\n")
file.close()
try:
    file = open("Cadastro.txt", "r", encoding="utf8")
    leitura_do_arquivo = file.read()
    print(leitura_do_arquivo)
    file.close()
except FileNotFoundError:
    print("Arquivo não encontrado")
