#Contexto: Uma competição de kart deseja classificar seus pilotos com base nos tempos
#registrados em 3 voltas.

#Enunciado: Escreva um programa modular contendo obrigatoriamente as seguintes funções:
#● menor_tempo(tempos): recebe uma lista de números reais e retorna o menor valor.
#● media_tempos(tempos): recebe uma lista de números reais e retorna a média
#aritmética.
#● classificar_piloto(media): recebe a média e retorna "Elite" (média < 50.0), "Profissional"
#(50.0 <= média < 65.0) ou "Amador" (média >= 65.0).
#● No programa principal, leia a quantidade N de pilotos. Para cada piloto, leia seu nome e
#os 3 tempos das voltas. Exiba os dados formatados de cada piloto e, ao final, o nome
#do piloto com a volta mais rápida de toda a competição. ATENÇÃO: É PROIBIDO
#utilizar min(), max(), sum(), len(), sort() e sorted().

#Entrada:
#Número N de pilotos. Para cada piloto: Nome (string) na primeira linha e 3 tempos (floats) na
#linha seguinte.

#Saída:
#Para cada piloto: "Piloto: NOME - Melhor: X.XX - Media: Y.YY - Categoria: C".
#Na última linha: "Campeao da Volta Mais Rapida: NOME".
#Exemplo de Entrada,Exemplo de Saída
#"2 Carlos, 48.5 52.0 49.5 Daniel, 66.0 64.5 70.0",Piloto: Carlos - Melhor: 48.50 - Media: 50.00 -
#Categoria: Profissional Piloto: Daniel - Melhor: 64.50 - Media: 66.83 - Categoria: Amador
#Campeao da Volta Mais Rapida: Carlos

def menor_tempo(tempos):
    menor = tempos[0]
    for i in range(len(tempos)):
        if tempos[i] < menor:
            menor = tempos[i]
    return menor

def media_tempos(tempos):
    soma = 0
    cont = 0
    for tempo in tempos:
        soma = soma + tempo
        cont = cont + 1
    media = soma / cont
    return media

def classificar_piloto(media):
    if media < 50.0:
        return "Elite"
    elif media < 65.0:
        return "Profissional"
    else:
        return "Amador"
#i -> nome dos pilotos
#j -> tempo das voltas

n = int(input())
campeao = ""
melhor_volta_global = 999999.0
for i in range(n):
    piloto = input().split()
    tempos_voltas = []
    for j in range(3):
        tempo = float(input())
        tempos_voltas.append(tempo)

    print(f"Piloto: {piloto} - Melhor: {menor_tempo(tempos_voltas):.2f} - Media: {media_tempos(tempos_voltas):.2f} - Categoria: {classificar_piloto(media_tempos(tempos_voltas))}")

    if menor_tempo(tempos_voltas) < melhor_volta_global:
        melhor_volta_global = menor_tempo(tempos_voltas)
        campeao = piloto
print(f"Campeao da Volta Mais Rapida: {campeao}")

    