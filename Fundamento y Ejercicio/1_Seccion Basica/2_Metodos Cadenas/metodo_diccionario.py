diccionario = {
    "nombre" : "carlos",
    "apellido": "dalto",
    "edad" : 2
}
# nos devuelve un objeto dict_item
clave = diccionario.keys()


# obteniendo un elemento con get() (si no encuentra nada el programa continua)
clave = diccionario.get("nombre")
# clave = diccionario[0] para mostrar tipo lista colocar esto en la diccionario -> 0 : "carlos"
print(clave)

# elimina todo del diccionario CLEAR
# diccionario.clear()

# permite eliminar un elemento del diccionario
diccionario.pop("nombre")


# nos permite recorrer item para obtener los elementos dict_item ITEM
recorrer = diccionario.items()
# print(recorrer)