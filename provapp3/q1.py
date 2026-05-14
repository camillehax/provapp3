vfinal=int(input("Digite o valor final: "))
ct= 0
for valor in range(0, vfinal + 1):
    print(valor)
    ct+= 1
print("A quantidade de valores gerada foi: ", ct)