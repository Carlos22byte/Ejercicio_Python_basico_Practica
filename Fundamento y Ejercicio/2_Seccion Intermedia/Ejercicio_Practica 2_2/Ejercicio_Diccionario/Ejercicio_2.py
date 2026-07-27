# Ejercicio 2

# Mostrar un valor específico.
datos_especifico = {
    "nombre" : "carlos",
    "apellido" : "coronel",
    "edad" : 23
}
# resultado = datos_especifico["edad"]
datos_especifico.pop("nombre")
# resultado = datos_especifico.fromkeys(["nombre", "apellido"]) # creando un diccionario
# datos_especifico.clear()-> permite eliminar todo lo q esta en el diccionario
print(datos_especifico)


# print(datos_especifico["nombre"], datos_especifico["apellido"])