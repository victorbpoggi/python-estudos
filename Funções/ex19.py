def media_voltas(tempos):
    media = sum(tempos) / len(tempos)   
    return media
tempos_voltas = []
for i in range(3):
    voltas = float(input("Digite os tempos nas voltas: "))
    tempos_voltas.append(voltas)
print(f"Média - {media_voltas(tempos_voltas)}")