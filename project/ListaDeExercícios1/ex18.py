cadastro = []
def menu():
    while True:
        print("\n===MENU INTERATIVO===\n1 - Cadastrar-se \n2 - Listar Usuário \n3 - Sair?\n")
        opcao = input("Escolha uma opção:")
        if opcao == "1" or opcao == "Cadastrar o Usuário":
            cadastro.append(input("Registre um nome de usuário. \n"))
        elif opcao == "2" or opcao == "Listar Usuário":
            for dev in cadastro:
                print(dev)
        elif opcao == "3" or opcao == "Sair":
            print("Encerrando o programa...")
            break
menu()
