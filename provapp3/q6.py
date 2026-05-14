print("Essas são todas as pedras de um dominó: ")
for lado1 in range(0, 7):
    for lado2 in range(lado1, 7):
        print(lado1, "-", lado2)