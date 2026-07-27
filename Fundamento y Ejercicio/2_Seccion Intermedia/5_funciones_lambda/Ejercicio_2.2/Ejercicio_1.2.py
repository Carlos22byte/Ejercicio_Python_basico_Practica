# filtar numero mayores
# dada la lista
# Obtén únicamente los números mayores que 20.
numeros = [3, 15, 9, 22, 30, 7, 45, 18]

# filterar poder ver loos numero mayores
numero_mayores = filter(lambda mayor:mayor>20, numeros)
# print(list(numero_mayores))

for numero in numeros:
    if numero > 20:
        print("este numero son mayores: ", numero)