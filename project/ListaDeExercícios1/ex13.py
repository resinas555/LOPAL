password = ["12345678"]
senha = " "
while senha != password:
    senha = input("Digite sua senha: ")
    if senha in password:
        print("Concebido")
        break
    else:
        print("Não concebido")

