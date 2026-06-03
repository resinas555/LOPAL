mamaefalei = int(input("Digite o valor do primeiro octeto: "))
print("Identificando...")
if mamaefalei >= 1 and mamaefalei<= 126:
    print("Classe A")
elif mamaefalei >= 128 and mamaefalei <= 191:
        print("Classe B")
else:
    print("Classe C")
