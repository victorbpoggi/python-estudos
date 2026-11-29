#Leia o nome e a cidade do usuário e mostre Nome: Gabriel | Cidade: São Paulo.
#f-string
print(f"Nome: Gabriel | Cidade: São Paulo")
#Faça a mesma saída, mas sem f-string, só usando + pra "colar" os textos.
print("Nome: " + "João" + " | " + "Cidade: " + "Campinas")
#Faça a mesma saída de novo, agora com o método .format().
nome = "Jason"
cidade = "Miami"
print("Nome: {} | Cidade: {}".format(nome, cidade))