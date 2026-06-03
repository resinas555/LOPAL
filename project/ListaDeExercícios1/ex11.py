nota = int(input("Insira a nota da primeira etapa:"))
nota2 = int(input("Insira a nota da segunda etapa:"))
nota3 = int(input("Insira  nota da terceira etapa:"))
print("Calculando sua nota...")
media = (nota+nota2+nota3)/ 3
print("Sua média foi", media)
if media>= 7:
    print("Você passou!") 
else:
    print("Você reprovou!")
