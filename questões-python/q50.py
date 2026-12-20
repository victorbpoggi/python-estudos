#Contexto: Um pequeno almoxarifado deseja implementar um sistema modular de controle de
#estoque com persistência dos dados em arquivo de texto e tratamento de exceções.
#Enunciado: Escreva um programa modular em Python que atenda às seguintes
#especificações:

#● Função carregar_estoque(nome_arquivo) : Abre o arquivo informado. Se o arquivo
#não existir (FileNotFoundError), retorna um dicionário vazio {}. Caso exista, lê as linhas
#no formato PRODUTO;QUANTIDADE e retorna o dicionário preenchido.

#● Função salvar_estoque(nome_arquivo, estoque) : Abre o arquivo no modo 'w' e
#grava todos os itens do dicionário no formato PRODUTO;QUANTIDADE.

#● Programa Principal : Exibe um menu iterativo (1 - Cadastrar/Atualizar, 2 - Consultar, 3 -
#Encerrar).
#● Na opção 1: solicita o nome do produto e a quantidade. Trate a leitura da quantidade
#com try...except ValueError. Adicione ao estoque (ou some à quantidade existente).
#● Na opção 2: solicita o nome do produto e exibe a quantidade atual ou "Produto nao
#encontrado".
#● Na opção 3: chama salvar_estoque para gravar no arquivo estoque.txt e encerra a
#execução com a mensagem "Sistema encerrado e dados salvos!".

#Entrada:
#Opções do menu e dados dos produtos.

#Saída:
#Mensagens de confirmação, relatórios de consulta e gravação do arquivo estoque.txt.
#Exemplo de Operação no Menu,Exemplo de Saída no Terminal
#"1, Parafuso, 50 2, Parafuso 3",Produto atualizado com sucesso! Estoque de Parafuso: 50
#Sistema encerrado e dados salvos!

def carregar_estoque(nome_arquivo):
    estoque = {}
    try:
        arquivo = open(nome_arquivo, "r", encoding="utf-8")
        for linha in arquivo:
            linha = linha.strip()
            if ";" in linha:
                partes = linha.split(";")
                produto = partes[0]
                qtd = int(partes[1])
                estoque[produto] = qtd
        arquivo.close()
    except FileNotFoundError:
        pass
    return estoque


def salvar_estoque(nome_arquivo, estoque):
    arquivo = open(nome_arquivo, "w", encoding="utf-8")
    for produto, qtd in estoque.items():
        arquivo.write(f"{produto};{qtd}\n")  # corrigido: faltava o \n
    arquivo.close()


# Programa Principal
nome_arquivo = "estoque.txt"
estoque_atual = carregar_estoque(nome_arquivo)
while True:
    opcao = input()
    if opcao == "1":
        produto = input().strip()
        while True:
            try:
                qtd = int(input())
                if qtd <= 0:
                    print("Quantidade deve ser maior que zero!")
                    continue
                break
            except ValueError:
                print("Entrada invalida! Digite um numero inteiro.")
        if produto in estoque_atual:
            estoque_atual[produto] += qtd
        else:
            estoque_atual[produto] = qtd
        print("Produto atualizado com sucesso!")  # corrigido: identação
    elif opcao == "2":
        produto = input().strip()
        if produto in estoque_atual:
            print(f"Estoque de {produto}: {estoque_atual[produto]}")
        else:
            print("Produto nao encontrado")
    elif opcao == "3":
        salvar_estoque(nome_arquivo, estoque_atual)
        print("Sistema encerrado e dados salvos!")
        break