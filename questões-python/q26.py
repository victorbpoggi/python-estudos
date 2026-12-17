#Contexto: O sistema de logística de uma transportadora trabalha com códigos de mercadorias
#no formato CAT-NNNN-X (três letras do departamento, um hífen, quatro dígitos numéricos, um 
# hífen e uma letra de validação final). Ocasionalmente, o primeiro caractere do código é capturado incorretamente pelo leitor óptico

#Enunciado: Escreva um programa que leia um código no formato LLL-NNNN-L e o caractere
#correto que deveria estar na primeira posição. Exiba a categoria (as 3 primeiras letras), o
#número de identificação (os 4 dígitos), o código lido ao contrário e o código devidamente
#corrigido. ATENÇÃO: Como strings são imutáveis em Python, monte o código corrigido
#obrigatoriamente por fatiamento e concatenação. É PROIBIDO utilizar o método .replace().

#Entrada:
#A primeira linha contém o código original no formato especificado. A segunda linha contém o
#caractere de correção (string de 1 caractere).

#Saída:
#Imprima quatro linhas conforme os rótulos: "Categoria: ..." , "ID: ..." , "Invertido: ..." e "Codigo
#Corrigido: ...".
#Exemplo de Entrada,Exemplo de Saída
#XBC-4582-Z A,Categoria: XBC ID: 4582 Invertido: Z-2854-CBX Codigo Corrigido: ABC-4582-Z

codigo = input().upper()
c_correto = input().upper()
## Reconstrução por fatiamento sem usar replace()
codigo_corrigido = c_correto + codigo[1:]
print(f"Categoria: {codigo[:3]} ID: {codigo[4:8]} Invertido: {codigo[::-1]} Codigo Corrigido: {codigo_corrigido}")