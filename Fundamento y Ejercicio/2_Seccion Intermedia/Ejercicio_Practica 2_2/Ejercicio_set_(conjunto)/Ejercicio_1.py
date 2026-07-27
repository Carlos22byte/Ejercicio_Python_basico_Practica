# Ejercicio 1

# Crear un conjunto y agregar un dato.

datos = set(["hola como esta", "estoy bien",("espero q bien")])
print(datos)



# otra forma
# permite editar y agregar los valores
hola = frozenset(["hola como", "espero q bien"]) # esta parte no permite agregar porque esta bloqueado
hola1 = {hola,"estoy bien"} # al cojer esta funcion o elemento podemos editar 
hola1.add("jesus")


# otra forma
resultado = {"hola11", "hola22"} 
resultado1 = frozenset(resultado) # permite tipo ordenado ({denro de un diccionario})
# resultado1 = frozenset("bien") # al colocar asi permite poner el texto en desosrden
# print(resultado1)

# esta forma
prueba = {frozenset(["hola", "esta"]): "espero bien"}


# una forma cuando se repite valores solo aparece una vez / no permite mostrar valores repetidos
# evita duplicado
# muestra = {"hola", "bien", "hola"}
# print(muestra)