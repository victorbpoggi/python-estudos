#Contexto: Uma calculadora de divisão de lucros entre sócios precisa lidar com possíveis erros
#de conversão de tipo e divisão por zero.

#Enunciado: Escreva um programa que leia o valor total do lucro (float) e o número de sócios
#(int). Utilize a estrutura try...except tratando explicitamente as exceções ValueError e
#ZeroDivisionError. Se o cálculo for bem-sucedido, utilize o bloco else para exibir "Lucro por
#socio: R$ X.00".

#Entrada:
#Duas linhas de entrada: Lucro Total e Número de Sócios.

#Saída:
#Em caso de sucesso: "Lucro por socio: R$ X.00"
#Em caso de ValueError: "Erro: Digite apenas numeros validos!"
#Em caso de ZeroDivisionError: "Erro: O numero de socios nao pode ser zero!"
#Exemplo de Entrada,Exemplo de Saída
#"10000.00, 0",Erro: O numero de socios nao pode ser zero!


try:
    lucro_total = float(input())
    num_socios = int(input())
    resultado = lucro_total / num_socios

except ValueError:
    print("Erro: Digite apenas numeros validos!")
except ZeroDivisionError:
    print("Erro: O numero de socios nao pode ser zero!")
else:
    print(f"Lucro por socio: R$ {resultado:.2f}")
