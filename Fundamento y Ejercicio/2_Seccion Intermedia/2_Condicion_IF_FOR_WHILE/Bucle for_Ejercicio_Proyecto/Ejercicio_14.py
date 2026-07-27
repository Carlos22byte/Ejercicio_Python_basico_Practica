# 14. Mostrar clave y valor de un diccionario.

diccionario = {
    "hola": "carloss",
    "apellido": "coronel"
}


# para mostrar clave y valor
for datos in diccionario.items():
    key = datos[0]
    values = datos[1]
    print(key, values )