#Crie a função preco_final(preco, desconto=10) que devolve o preço com o desconto aplicado (em %). Se ninguém informar o desconto, usa 10%.

#O input do preço fica fora da função.

# Testes:

#preco_final(100) → 90.0
#preco_final(100, 25) → 75.0
#preco_final(desconto=50, preco=80) → 40.0 (repara na ordem trocada!)
def preco_final(preco, desconto=10):
    preco_total = preco - (preco*(desconto/100))
    return preco_total

preco_sem_desconto = float(input("Informe o preço final do produto sem desconto: "))

print(f"Valor final: {preco_final(preco_sem_desconto)}")
print(f"{preco_final(preco_sem_desconto,desconto=25)}")
print(f"{preco_final(preco_sem_desconto,desconto=50)}")
