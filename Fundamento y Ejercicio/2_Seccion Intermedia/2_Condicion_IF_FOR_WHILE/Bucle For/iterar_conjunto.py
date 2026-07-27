animales = {"gato", "perro", "loro", "cocodrilo"}
numeros = {52, 16,14,72}

# # recorriendo la conjunto animales
for animal in animales:
    print(animal)

# recorriendo la conjunto numeros y mutiplicados cada valor por 10
for numero in numeros:
    resultado = numero * 10
    print(resultado)


# iteramos dos conjunto del mismo tamaño al mismo tiempo
for numero, animal in zip(animales, numeros):
    print(f"recorriendo lista 1: {numero}")
    print(f"recorriendo lista 1: {animal}")


# para recorrer una conjunto LEN muestra la cantidad de elemento
# # pero esta no es la forma correcta de recorrer una lista
# for num in range(len(numeros)):
#     print(numeros[num]) # esta no es la forma correcta de ejecutar bucle con es con set


# forma correcta de recorres una conjunto con su indice
for num in enumerate(numeros):
    # colocar indice [0] y valor [1]
    indice = num[0]
    valor = num[1]
    print(f"el indice es: {indice}, el valor es: {valor}")

# usadno el else: uestra al conjunto del bucle
for numero in numeros:
    print(f"ejecutando el ultimo bucle, valor actual: {numero}")
else: 
    print("el bucle termino")

# todo lo anterior funciona exactamente igual para tuplas y lista