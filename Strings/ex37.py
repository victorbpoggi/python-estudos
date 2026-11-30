#Menu que repete
#Faça um menu com 3 opções: 1) Dizer oi, 2) Dizer tchau, 3) Sair. 
#Ele deve repetir até o usuário escolher 3. Se digitar outra coisa, mostre Opção inválida!.

while True:
    print("MENU: 1) Dizer oi, 2) Dizer tchau, 3) Sair. ")
    
    option = input("Digite uma de nossas opções entre (1-3): ").strip()

    if option == "1":
        print("Dizer Oi")
    elif option == "2":
        print("Dizer thau")
    elif option == "3":
        print("Sair")
        break
    else:
        print("Opção inválida!")
