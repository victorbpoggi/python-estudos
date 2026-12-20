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