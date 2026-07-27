# Contexto

# La universidad desea registrar estudiantes.

# Solicita:
# Nombre
# Carrera
# Edad
# Promedio
# Guarda en un diccionario.
# Validación

# Si el promedio es mayor o igual a 8:
# Estudiante aprobado

# Caso contrario:
# Estudiante reprobado
# Operadores lógicos

# Si:
# Promedio >= 8
# Y
# Edad >= 18

# Mostrar:
# Puede postular a beca
# Métodos de cadena
# Nombre → Capitalize
# Carrera → Upper
# Mostrar reporte completo.

print("\n ----------Datos del estudiantes ------------")
nombre = input("Ingrese el nombre del estudiante: ")
carrera = input("Ingrese la carrera: ")
edad = int(input("Ingrese la edad del estudiante: "))
promedio = float(input("Ingrese el promedio del estudiante: "))

# guardar diccionario
# para guardar los datos
nombre = nombre.capitalize()
carrera = carrera.upper()


datos_estudiante = {
    "nombre" : nombre,
    "carrera" : carrera,
    "edad" : edad,
    "promedio" : promedio
}


# validacion
if promedio >= 8 :
    print("Estudiante aprobado")
else:
    print("Estudiante reprobado")

if promedio >= 8 and edad >= 18:
    print("puede postular beca")

# mostrar
print("\n ----------Datos del estudiantes ------------")
# esto lo muestra
# print(nombre.capitalize())
# print(carrera.upper())
print(datos_estudiante)
# print(datos_estudiante["carrera"])
