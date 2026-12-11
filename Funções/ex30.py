#Validação de inteiro usando função
def faixa_int(pergunta, mínimo, máximo):
    while True:
        v=int(input(pergunta))
        if v<mínimo or v>máximo:
            print(f"Valor inválido. Digite um valor entre {mínimo} e {máximo}")
        else:
            return v

print(f"O valor é: {faixa_int("Digite um valor entre 1 e 5: ", mínimo=1, máximo=5)}")