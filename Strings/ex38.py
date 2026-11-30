#Comece com mensagem = "". Faça um menu com:

#1.Acrescentar um trecho ao final
#2.Apagar o último caractere
#3.Mostrar a mensagem
#4.Sair

mensagem = ""

while True:
    print("MENU: 1) Acrescentar um trecho ao final, 2) Apagar o último caractere, 3)Mostrar a mensagem 4) Sair. ")
    
    option = input("Digite uma de nossas opções entre (1-4): ").strip()
    trecho_final = input("Adicione um trecho final: ").strip()
    
    if option == "1":
        trecho = input("Digite o trecho: ")
        mensagem = mensagem + trecho
    elif option == "2":
        if mensagem == "":
            print("A mensagem está vazia!")
        else:    
            mensagem = mensagem[:-1]
    elif option == "3":
        if mensagem == "":
            print("A mensagem está vazia!")
        else:
            print(f"Mensagem: {mensagem}")
    elif option == "4":    
        print("Sair")
        break
    else:
        print("Opção inválida!")