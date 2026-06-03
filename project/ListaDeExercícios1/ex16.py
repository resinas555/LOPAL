produtos = []
for i in range(5):
    preco = float(input("Coloque o preço dos produtos em R$:"))
    produtos.append(preco)
st = sum(produtos)
print("\nSubtotal: R$", st)
taxa = (st * 0.1)
print("Imposto de 10%: R$", taxa,)
print("Valor final: R$", taxa + st)

