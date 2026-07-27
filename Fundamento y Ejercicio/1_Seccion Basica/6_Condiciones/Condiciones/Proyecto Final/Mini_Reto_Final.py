# Sistema de Universidad

# Guarda:

# Nombre
# Edad
# Promedio
# Carrera
# El estudiante será aceptado si:
# Edad mayor o igual a 18
# Promedio mayor o igual a 7

# Utiliza:

# Variables
# Comparaciones
# and
# if else

# y muestra el resultado.
nombre = input("Ingrese el nombre del estudiantes: ")
edad = int(input("Ingrese la edad del estudiante: "))
promedio = float(input("Ingrese el promedio: "))
carrera = input("Ingrese la carrera: ")

print("la carrera sera aceptada si cumpla con esta condicion")


# porque no funcion OR porque las dos cosas deben cumplirse al mismo tiempo
# porque basta q una sea verdad para que el resto sea verdadero
if edad >= 18 and promedio >= 7:
    print("sera aceptado")
elif edad < 18 and promedio >= 7:  
    print("cumple con el promedio pero es menor de edad")
else:
    print("no es aprobado y no sera aceptado")