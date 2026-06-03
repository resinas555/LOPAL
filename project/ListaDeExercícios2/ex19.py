mamaefalei = ["80", "443"]
luvadepedreiro = ""
while luvadepedreiro != mamaefalei:
    luvadepedreiro = input("Digite a porta de rede: ")
    if luvadepedreiro == "80" or luvadepedreiro == "443":
        print("Porta liberada")
        break
    else:
        print("Acesso negado")