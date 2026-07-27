# lista metodos
# podemos crear una lista con  LIST
lista = list([ "carlos", 1234,"estoy bien", True])
resultado = len(lista) #cuenta cuando elemento hay en la lista
# print(lista)
# print(resultado)

# para poder agregar una lista
lista.append("estoy bien")
# print(lista)

# agregando un elemento a la lista en un indice especifico
lista.insert(2,"estoy sano")

# agregrando varios elementos a la lista a una lista
lista.extend([False, 124])
 
# eliminando un elemento de la lista por su indice
# [-1] permite eliminar el ultimo elemento
# [-2] permite eliminar el penultimo elemento
lista.pop(2)

# removiendo un elemento  dela lista por su valor
lista.remove("carlos")
print(lista)

# permite ordenar lista en forma ascendentes
# (si usamos el parametro reverse=true lo ordena en reversa)
# lista.sort(reverse=True)

# aqui podemor invertirs los elementos REVERSE para mostrar todo sacar SORTs
# lista.reverse()
# print(lista)

# lista.index("carlos")
print(lista.index("hola")) 