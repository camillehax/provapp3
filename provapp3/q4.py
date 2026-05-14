soma = 0
for valor in range(1, 501):
    if valor % 2 != 0 and valor % 3 == 0:
        soma += valor

print("Soma total:", soma)