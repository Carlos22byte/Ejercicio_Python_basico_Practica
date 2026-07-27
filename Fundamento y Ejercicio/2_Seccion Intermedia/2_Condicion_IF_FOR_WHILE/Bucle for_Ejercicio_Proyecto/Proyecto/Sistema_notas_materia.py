# Sistema de Notas por Materia
# 📌 Objetivo

# Crear un programa que:

# Pida cuántos estudiantes se van a registrar
# Para cada estudiante:
# nombre
# 3 materias (ej: Matemáticas, Inglés, Programación)
# una nota por materia
# Calcule el promedio de cada estudiante
# Muestre resultados finales

numero = int(input("Ingrese numero estudiante: "))
estudiantes = []

for i in range(numero):
    nombre = input("Nombre del estudiante: ")
    materia = []
    notas = []
    
    # repetir 3 veces materia y notas
    for datos in range(3):
        materias_lista = input(f"Ingrese el nombre de la materia: {datos+1}: ")
        notas_lista = float(input(f"Ingrese lista de notas0 {materia}: "))

        # aqui permite guardar
        materia.append(materias_lista)
        notas.append(notas_lista)

    promedio = sum(notas)/ len(notas)

    # guarda estudiante
    estudiante = {
        "nombre" : nombre,
        "materias" : materias_lista,
        "notas" : notas_lista,
        "promedio": promedio
    }

    estudiantes.append(estudiante)
print(estudiante)