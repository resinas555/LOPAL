mamaefalei = int(input("Digite o valor atual da sua bolsa auxílio: R$ "))
if mamaefalei < 1000:
    luvadepedreiro = mamaefalei * 1.15
    print("O valor recebeu um aumento de 15%")
    print("Valor após aumento: R$", luvadepedreiro)
elif mamaefalei >= 1000:
    luvadepedreiro2 = mamaefalei * 1.1
    print("O valor recebeu um aumento de 10%")
    print("Valor após aumento: R$", luvadepedreiro2)
