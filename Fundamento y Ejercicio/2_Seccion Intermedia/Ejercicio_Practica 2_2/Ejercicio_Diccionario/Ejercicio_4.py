# Ejercicio 4

# Usar fromkeys().
#crear un diccionario a partir de esta clave

# ejemplo 1
datos = dict.fromkeys([
    "hola", "bien"], "espero")
print(datos)

# ejemplo 2 sin el valor al no asignarlo un valor tira none
clave = ("hola","bien", "genial")
datos = dict.fromkeys(clave)
print(datos)


# ejmplo # -> asignar el valor se coloca en cada variable bueno
clave2 = ("hola", "estoy ", "excelente")
datos2 = dict.fromkeys(clave2, "bueno")
print(datos2)

# ejemplo 4 -- con el metodo set
clave3 = {"hola", "excelent", "aburrido"}
datos3 = dict.fromkeys(clave3, "abrazo")
print(datos3)