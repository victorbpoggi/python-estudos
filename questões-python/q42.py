#Contexto: Um banco digital utiliza verificações lógicas modulares para concessão de linhas de
#crédito baseadas no ano de nascimento e na renda mensal do cliente.

#Enunciado: Escreva duas funções:
#1. eh_maior_de_idade(ano_nascimento, ano_atual): retorna True se a idade for maior ou
#igual a 18 anos e False caso contrário.
#2. classificar_credito(renda): retorna "NEGADO" para renda menor que 2000.00,
#"PADRAO" para renda entre 2000.00 e 5000.00 (inclusive) e "VIP" para renda superior a
#5000.00.
#3. No programa principal, leia o ano de nascimento, o ano atual e a renda. Se for maior de
#idade, exiba a classificação do crédito; caso contrário, exiba "CADASTRO REJEITADO:
#MENOR DE IDADE".

#Entrada:
#Três números: ano de nascimento (int), ano atual (int) e renda (float).

#Saída:
#A classificação do crédito ou a mensagem de rejeição.
#Exemplo de Entrada,Exemplo de Saída
#"2000, 2026, 3500.00",PADRAO

def eh_maior_de_idade(ano_nascimento, ano_atual):
    idade = ano_atual - ano_nascimento
    if idade >= 18:
        return True
    return False

def classificar_credito(renda):
    if renda < 2000.00:
        return "NEGADO"
    elif renda <= 5000.00:
        return "PADRAO"
    else:
        return "VIP"


ano_nascimento = int(input())
ano_atual = int(input())
renda = float(input())

if eh_maior_de_idade(ano_nascimento,ano_atual):
    print(classificar_credito(renda))
else:
    print("CADASTRO REJEITADO: MENOR DE IDADE")
