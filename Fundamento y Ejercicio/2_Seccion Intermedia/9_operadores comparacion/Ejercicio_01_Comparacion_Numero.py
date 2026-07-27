# Crea un programa que:

# Guarde la información de un estudiante en un diccionario:
# Nombre
# Edad
# Carrera
# Promedio
# Muestre todos los datos.
# Compare si el promedio es mayor o igual a 7.
# Indique si el estudiante aprueba o reprueba.

nombre = "carlos"
edad = 23
carrera = "ingenieria sistemas"
promedio = 2.0

print(f"mi nombre es: {nombre}, mi edad: {edad}, carrera: {carrera}, mi promedio: {promedio}")

# compara si el promedio es mayor o igual  a 7 
if promedio >= 7:
    print("aprueba el semestre")
elif promedio <= 7:
    print("reprueba")