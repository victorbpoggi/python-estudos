#Contexto: Uma biblioteca acadêmica precisa formatar o nome completo dos autores para o
#padrão de citação bibliográfica ABNT (SOBRENOME, Demais Nomes) e gerar um identificador
#institucional com as iniciais.

#Enunciado: Escreva um programa que leia o nome completo de uma pessoa (contendo no
#mínimo dois nomes). Utilizando obrigatoriamente o método .split(), separe o nome em palavras.
#Monte a citação ABNT com o último sobrenome em maiúsculo seguido por vírgula e o restante
#do nome em formato de título. Em seguida, utilizando obrigatoriamente .join(), monte as iniciais
#de todos os nomes separadas por pontos.

#Entrada:
#Uma linha contendo o nome completo.

#Saída:
#Linha 1: "Citacao: SOBRENOME, Demais Nomes".
#Linha 2: "Iniciais: I.N.I.T.".
#Exemplo de Entrada,Exemplo de Saída
#marcelo arcoverde lima,"Citacao: LIMA, Marcelo Arcoverde Iniciais: M.A.L."

nome = input().strip().title()

palavras = nome.split()
print(f"Citacao: {palavras[-1].upper()}, {" ".join(palavras[:-1])}")
lista_iniciais = []
for c in palavras:
    lista_iniciais.append(c[0])
print(f'Iniciais: {'.'.join(lista_iniciais)}.')

#Lista de revisão que enviaram no grupo da minha sala, nada aqui tem autoria minha. Minha única autoria é de apenas cunho pedagógico disciplinar.
#Att: Victor Henrique Braga Poggi