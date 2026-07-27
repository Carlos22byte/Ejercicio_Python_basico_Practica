# 12. Mostrar únicamente las claves de un diccionario.
diccionario = {
    "hola": "carloss",
    "apellido": "coronel"
}

# mostrar la clave
# for key in diccionario:
#     print(key)

for datos in diccionario:
    key = datos[0]
    print(datos)