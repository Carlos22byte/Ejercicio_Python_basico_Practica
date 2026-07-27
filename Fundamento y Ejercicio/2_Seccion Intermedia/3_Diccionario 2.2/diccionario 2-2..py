# creando diccionario con dict
diccionario = dict(nombre="carlos", apellido="coronel")

# lista no pueden ser claves y usamos frozenset para meter conjunto
# diccion = {("carlos", "rancio"): "coronel"}
diccionario = {frozenset(["carlos", "coronel"]): "arias"}
# diccionario = {frozenset(["carla", "porque"]): "jesus"}
# podemos consultar
print(diccionario[frozenset(frozenset(["carla", "porque"]))])

# creando diccionario con fromkeys() valor por defecto: none
diccionario = dict.fromkeys(["nombre", "apellido"])

# creando diccionario con fromkeys(), cambiando el valor por defecto a "nose"
diccionario = dict.fromkeys(["nombre", "apellido"], "nose")
# print(diccionario)