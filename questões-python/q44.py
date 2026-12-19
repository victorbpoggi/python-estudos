#Contexto: O sistema de recepção de uma pousada precisa registrar os dados dos hóspedes
#que fazem check-in em um arquivo de texto .txt para controle do turno da noite.

#Enunciado: Escreva um programa que leia a quantidade N de hóspedes. Em seguida, leia o
#nome e o número do quarto de cada hóspede. O programa deve abrir (ou criar) o arquivo
#hospedes.txt no modo de escrita ('w'), gravando a primeira linha com a frase "Registros de
#Check-in: N hospedes". A partir da segunda linha, cada linha deve conter "Quarto Q - Hospede:
#NOME". Ao final, feche o arquivo e exiba "Arquivo gerado com sucesso!".

#Entrada:
#Número N seguido por N pares de linhas (Nome e Número do Quarto).

#Saída:
#Mensagem no terminal "Arquivo gerado com sucesso!" e a criação do arquivo hospedes.txt.
#Exemplo de Entrada,Exemplo de Conteúdo Gerado no Arquivo hospedes.txt
#"2, Beatriz, 101, Rodrigo, 204",Registros de Check-in: 2 hospedes Quarto 101 - Hospede: Beatriz Quarto 204 - Hospede: Rodrigo

n = int(input())

file = open("hospedes.txt", "w", encoding="utf8")
file.write(f"Registros de Check-in: {n} hospedes\n")
for i in range(n):
    nome = input().title().strip()
    quarto = int(input())
    file.write(f"Quarto {quarto} - Hospede: {nome}\n")
file.close()

print("Arquivo gerado com sucesso!")




