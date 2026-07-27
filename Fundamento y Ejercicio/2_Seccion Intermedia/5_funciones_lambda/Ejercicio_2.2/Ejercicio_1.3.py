# filtrar nombres
nombres = [
    "Carlos",
    "Ana",
    "Pedro",
    "Luis",
    "Sofia",
    "Juan",
    "Maria"
]
# Mostrar solamente los nombres cuya longitud sea mayor a 5 caracteres.

mostra_nombre = filter(lambda nombre: len(nombre) > 4, nombres)
print(list(mostra_nombre))

