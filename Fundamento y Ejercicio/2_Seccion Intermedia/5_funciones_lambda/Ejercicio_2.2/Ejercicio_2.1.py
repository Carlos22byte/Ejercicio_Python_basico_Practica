# hacer un ejercicio los predido
# lambda, filter, list,parametro, build
# falto el profe y los pibes van armar la clase
# pedri el nombre y la edad de los compañeros que vinieron hoy a clases

# funcion para obtener al asistente y al profesor segun la edad
def obtener_compañeros(cantidad):
    
    # creando la lista con los compañeros
    compañeros = []

    # ejecutando un for para pedir informacion de cada compañero
    for i in range(cantidad):
        nombre = input("Ingrese nombre del compañero: ")
        edad = int(input("Ingrese la edad: "))
        compañero = (nombre,edad)

        # agregando la informacion a la lista
        compañeros.append(compañero)

    # crear lista o tuplas ordenar segundo parametro
    # ordenandolos de menor a mayor segund su edad
    compañeros.sort(key=lambda x:x[1])

    # compañeros[x]: devuelve una tupla con (nombre,edad) y despues accdemos al nombre
    # para definir al asistente y al profesor
    asistente = compañeros[0][0]
    profesor = compañeros[-1][0]

    # para poder retornar la funcion en la tupla
    return asistente, profesor

# deseampaquetamos lo que nos retorna la funcion
asistente, profesor = obtener_compañeros(5)

# mostrando los resultado
print(f"el asistente es: {profesor} y su asistente es {asistente}")
