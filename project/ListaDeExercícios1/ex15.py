produto = str(input("Digite o nome do produto: "))
qa = int(input("Qual a quantidade atual deste produto? "))
qv = int(input("Qual a quantidade vendida deste produto? "))
print(qa-qv)
if qa - qv <= 0:
    print("O estoque de", produto, " acabou, reabasteça urgentemente!" )
else:
    print("Esta tudo correndo como deve :)")
