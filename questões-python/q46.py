#Contexto: Um caixa de supermercado digita o preço de produtos. Erros de digitação (como
#inserir letras em vez de números) não podem fazer o programa travar repentinamente durante
#o atendimento.

#Enunciado: Escreva um programa que leia o preço de 5 produtos e armazene-os em uma
#lista. Para a leitura de cada produto, utilize um laço while True com um bloco try...except
#ValueError. Caso o usuário digite uma entrada inválida (não conversível para float), o programa
#deve exibir "Entrada invalida! Digite um valor numerico." e solicitar novamente a entrada do
#mesmo produto. Ao final, exiba a soma total dos 5 produtos.

#Entrada:
#Valores numéricos reais ou entradas com erro.

#Saída:
#Aviso de erro para entradas inválidas e "Total da Compra: R$ X.00" ao final.
#Exemplo de Entrada,Exemplo de Saída
#"10.50, dez, 15.00, 20.00, cinco, 5.00, 10.00",Entrada invalida! Digite um valor numerico.
#Entrada invalida! Digite um valor numerico. Total da Compra: R$ 60.50

lst =[]
for i in range(5):
    while True:
        try:
            preco = float(input())
            lst.append(preco)
            break
        except ValueError:
            print("Entrada invalida! Digite um valor numerico.")
print(f"Total da Compra: R$ {sum(lst):.2f}")