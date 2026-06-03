numeros = []
par = 0
print("===DIGITE 10 NÚMEROS DE SUA ESCOLHA===\n")
for i in range (10):
    numeros.append(int(input("Digite um número: ")))
for numero in numeros:
    if numero % 2 == 0:
        print(numero, "- Par")
        par+=1
    else:
        print(numero, "- Ímpar")
print("\nSão", par, "Números pares")
