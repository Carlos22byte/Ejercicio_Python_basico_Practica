# practia de pertenencia
nombre = "carlos"

texto = f"hola {nombre } estoy perfecto"


# no esta este valor dentro de otro valor
# verifica si una palabra o texto no se encuentra dentro de otra cadena

# osea busca Hola dento de inicio
print("luis" not in texto) # false

# esta el valor dentro de otro valor 
# osea carlos esta dentro de la variable inicio sale true
print("carlos" in texto)




# tupla con if
diccionario = {
    "fruta": "manzana",
    "hola": "pera",
    "fruta3": "sandia",
    "fruta4": "banana"
}

nombre = input("Ingrese el nombre de la fruta: ")

if nombre in diccionario.values():
    print("si existe")
else:
    print("no exisite")


lista  = ["hola", 34, "carlos", 43]

lista[2] = "estoy bien"

print(lista)











