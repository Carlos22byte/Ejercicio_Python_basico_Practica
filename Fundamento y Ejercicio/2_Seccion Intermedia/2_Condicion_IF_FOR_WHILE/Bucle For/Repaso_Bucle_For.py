# para poder agregar -> enumarate, zip
nombres = ["carlos", "ecuador", "ciudad"]
datos = ["ciencia datos", "quito", "españa"]

# bucle for poner la enumaracion
# muestra la posicion del indice de cada elemento
# for indice, (nombre,dato) in enumerate(zip(nombres, datos)):
#     print(indice, nombre, dato)

for nombre in enumerate(nombres):
    print(nombre)

# para mostrar valor y datos
# diccionario = {
#     "carlos": "coronel",
#     "edad":23,
#     "ciudad": "Guayaquil"
# }

# # para mostrar clave
# for key in diccionario:
#     print(key)

#     # para mostrara los valores
# for valor in diccionario.values():
#     print(valor)

# # para poder mostrar clave y valor
# for items in diccionario.items():
#     print(items)