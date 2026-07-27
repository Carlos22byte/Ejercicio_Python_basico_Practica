# forma no optima de sumar valores
# def suma(lista):
#     numero_sumados = 0
#     for numero in lista:
#         numero_sumados = numero_sumados + numero
#     return numero_sumados
# resultado = suma([5,3,9,10,20])



# forma optima de sumar valores
def suma_total(numeros):
    return sum([*numeros])

resultado2 = suma_total([5,3,9,10,20,3])
print(resultado2)



# los mismo que arriba pero utilizando el operador * como argumento (*args)
def suma(nombre, *numeros): #el numero de parametro que queremos pasar
    return f"{nombre}, la suma de tu numeros es: {sum(numeros)}"

resultado = suma("Carlos", 5,3,1,10,20,3)
# print(resultado)

