# datos la siguiente lista 
numeros = [12, 5, 8, 21, 14, 33, 40, 17, 2]
# Obtén una nueva lista que contenga únicamente los números pares utilizando filter() y una función lambda.
datos = filter(lambda pares:pares%2 == 0, numeros)
print(list(datos))