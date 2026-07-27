# Ejercicio 3

# Agregar una materia nueva.

materia = {"ciencia naturales", "matematica", "fisica"}
# materia.add("English") #aqui estamos agregando una materia
materia.update(["estudio sociales", "eca"]) # esta permite actualizar cualquiere valor porque esta permite agregar varios elemento
print(materia)
# materia2 = {"eca", "arte"}

# frozenset permite no hacer cambios
hola = {frozenset(["hola", "como esta" "espero bien"]): "no estoy bien"}
hola1 = {"hola", "bien"}
hola2 = frozenset(hola1) # permite poner al reves las palabra cuando se trabaja set y frozenset
print(hola1)

# resultado = materia2.issuperset(materia) # indica si es mayor materia2 con materia1 por eso tira falso
# print(materia)


