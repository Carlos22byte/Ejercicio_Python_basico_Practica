#creando conjutnto set
conjunto = set(["datos", "datos2" , ("carlos", "carlos")])
conjunto.add("jesus")
# print(conjunto)


# metiendo un conjunto dentro de otro conjunto
conjunto1 = frozenset(["datos1", "datos2"]) # esta no permite editar
conjunto2 = {conjunto1, "datos 3"} # permite editar

# cuando coje la funcion conjunto1 esta bloqueado no permite agregar
#pero cuando esta en conjunto2 porque esta abierto si se puede agregar
# conjunto1.add("datos")
conjunto2.add("jesus") 
print(conjunto2)

# otro ejemplo de frozenset con set 
datos = {"carlos", "coronel"}
resu = frozenset(datos)
# print(resu)







# teoria de conjunto
conjunto1 = {1,4,5,3}
conjunto2 = {1,3,5}

# verificando si es un subconjunto
resultado = conjunto2.issubset(conjunto1) # primer forma
resultado = conjunto2 <= conjunto1 # segunda forma

# verificar el superconjunto
resultado = conjunto2.issuperset(conjunto1) #primer forma
resultado = conjunto2 > conjunto1 # segunda forma

# verficar si hay algun numero en comun
resultado = conjunto2.isdisjoint(conjunto1)
# print(resultado)



# metodos comunes 
# numeros.add(4)
# numeros.remove(2)
# numeros.union({5, 6})
# numeros.intersection({3, 4, 5})
# numeros.issubset({1, 2, 3, 4})