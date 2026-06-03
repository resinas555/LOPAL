mamaefalei = 1
bob = 0
alice = 0
while mamaefalei != 0:
    mamaefalei = input("Vote em um dos candidatos abaixo\n1 - Alice\n2 - Bob\n0 - Sair\n")
    if mamaefalei == "1" or mamaefalei == "Alice":
        alice += 1
        print("Voto concluído!")
    elif mamaefalei == "2" or mamaefalei == "Bob":
        bob += 1
        print("Voto concluído!")
    else:
        print("Saindo...")
        print("Bob ficou com: ", bob, " votos\nAlice fcou com", alice, " votos")
        break
