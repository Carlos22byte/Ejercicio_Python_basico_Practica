# 1: Sistema de Registro de Estudiantes

# 1. Pedir cuántos estudiantes desea registrar.
# 2. Usar un for para registrar los estudiantes.
# 3. Guardar nombre, edad y carrera.
# 4. Mostrar la lista completa de estudiantes.
# 5. Mostrar la cantidad total de estudiantes registrados.
# 6. Mostrar cada estudiante numerado.

numero_estudiantes = int(input("Ingrese el numero de estudiantes a registrar: "))
estudiantes =  []
for datos in range(numero_estudiantes):
    nombre = input("Ingrese el nombre: ")
    edad = int(input("Ingrese la edad: "))
    carrera = input("Ingrese la carrera: ")
    
    estudiante = {
        "nombre" : nombre,
        "edad" : edad,
        "carrera" : carrera
    }

    estudiantes.append(estudiante)
# mostrar
print(f"mostrar todo: {estudiantes}")
# mostrar el total estudiante
print(f"mostrar: {len(estudiantes)}")

for i , est in enumerate(estudiantes, start=1):
     print(f"{i}. Nombre: {est['nombre']}, Edad: {est['edad']}, Carrera: {est['carrera']}")
     
