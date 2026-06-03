Lista = ["Rian", "Maria", "Gabriel", "Pedro","Rodrigo"]
for nome in Lista:
    print(nome)

chamado = input("Escolha um nome que já foi chamado para remover a lista: ")
confirm = input("Deseja remover da lista? ").lower()

if confirm == "sim":
    if chamado in Lista:
        print("Removendo...")
        Lista.remove(chamado)
        print(f"Lista atualizada: {Lista}")
    else:
        print("Nome não encontrado na lista.")
else:
    print("Processo cancelado.")
