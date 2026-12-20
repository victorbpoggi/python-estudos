#Contexto: O departamento de TI precisa processar um arquivo de log pré-existente chamado
#acessos.txt para identificar quantas conexões foram aceitas e quantas foram negadas.

#Enunciado: Escreva um programa que abra o arquivo acessos.txt no modo de leitura ('r').
#Percorrendo todas as linhas do arquivo (utilizando .readlines() ou iteração direta sobre o
#manipulador), conte quantas linhas contêm a palavra "PERMITIDO" e quantas contêm a
#palavra "NEGADO". Ao final, exiba o total de acessos e o percentual de acessos permitidos

##Entrada:
#Nenhuma entrada pelo teclado (o programa lê o arquivo acessos.txt).

#Saída:
#"Total de Acessos: T - Permitidos: P (X.0%) - Negados: N"
#Exemplo de Conteúdo do Arquivo acessos.txt,Exemplo de Saída
#USUARIO_01 PERMITIDO USUARIO_02 NEGADO USUARIO_03 PERMITIDO USUARIO_04
#PERMITIDO,Total de Acessos: 4 - Permitidos: 3 (75.0%) - Negados: 1

try:
    arquivo = open("acessos.txt", "r", encoding= "utf8")
    linhas = arquivo.readlines()
    arquivo.close

    total = 0
    permitidos = 0
    negados = 0
    for linha in linhas:
        if linha in "PERMITIDO":
            permitidos += 1
            total += 1
        elif linha in "NEGADO":
            negados += 1
            total += 1
    if total > 0:
        percentual_permitidos = (permitidos*100) / total
        print(f"Total de Acessos: {total} - Permitidos: {permitidos} ({percentual_permitidos:.1f}%) - Negados: {negados}")
except FileNotFoundError:
    print("Arquivo não encontrado")