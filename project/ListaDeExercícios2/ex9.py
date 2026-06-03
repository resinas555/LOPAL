print("===MONITORAMENTO DE PRESENÇA===\n")
mamaefalei = int(input("Digite o percentual de faltas acumuladas: "))
if mamaefalei >= 12.5:
    print("Ateção: limite de ausência atingido.")
else:
    print("Frequência regular.")
