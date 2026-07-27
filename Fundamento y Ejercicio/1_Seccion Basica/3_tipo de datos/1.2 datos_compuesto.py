# creando una lista (se pueden modificar)
lista = [ "carlos", "coronel", True, 34]


# esto es valido porque permite agregar otro elemento al indice colocado
lista[3] = "pelicula" 

# permite cuantos valor hay en nuestra variable
# print(len(lista))

# # permite agregar un valor al final
# lista.append("arias")
# print(lista)

# creando una tupla (no permite modificar)
tupla = ("carlos", "coronel", True, 34)

# no podemos modificar los valor agregar a nuestra variable porque
# si no tira error
# tupla[2] = "koji"

# print(lista[3])

# creando un conjunto (set) permite poner (entre llaves {})
# no tienen orden fijo pero no permite tener datos iguales
# no permite acceder por indice, no almacenan datos duplicados
conjunto = {"carlos", "coronel", True, 35}

# si queremos modificar los elemento agregado
tupla = {"estoy bien mijo"}

# no permite agregar en indice
# print(conjunto[2]) -> no permite acceder al elemento

# creando un diccionario (dict)/ agragar datos y un valor
diccionario = {
    'nombre' : "carlos",
    'apellido' : "coronel",
    'edad' : 23,
    'altura': 1.70
}

# print(diccionario[2])
