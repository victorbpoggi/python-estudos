#Crie media(n1, n2) que retorna a média. Leia as duas notas (podem ter vírgula decimal, tipo 7.5)
#e mostre o resultado com duas casas decimais. Exemplo: Média: 7.25.
def media(n1,n2):
    return (n1+n2)/2


nota1 = float(input("Digite sua nota: "))
nota2 = float(input("Digite sua nota: "))
x = media(nota1, nota2)
print(f"Média: {x:.2f}")