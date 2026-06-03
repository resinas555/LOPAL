mercado = []
def menu():
    while True:
        print("===LISTA DO SUPERMERCADO===\n1.Listar Produtos.\n2.Sair.\n")
        mamaefalei = input ("Escolha uma das opções. \n")
        if mamaefalei == "1" or mamaefalei == "Listar Produtos" or mamaefalei == "listar":
            mercado.append(input("\nListe Seus prodtuos abaixo\n"))
        elif mamaefalei == "2" or mamaefalei == "Sair" or mamaefalei == "sair":
            for mamaefalei in mercado:
                print(mamaefalei)
            break
        else:
            print("\nOpção não encontrada...\n")
menu()
