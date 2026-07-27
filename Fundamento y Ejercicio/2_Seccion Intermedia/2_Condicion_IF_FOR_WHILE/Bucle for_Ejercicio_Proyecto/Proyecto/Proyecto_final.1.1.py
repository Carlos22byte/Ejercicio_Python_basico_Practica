# 🧩 Proyecto: Sistema de Notas de Estudiantes
# 🎯 Objetivo

# Crear un programa que registre estudiantes y calcule su promedio final.

# 📌 Requisitos
# 1. Pedir cuántos estudiantes se registrarán

# 👉 Debes usar input() y convertir a int.

# 2. Para cada estudiante pedir:
# Nombre
# Nota 1
# Nota 2
# Nota 3

numero = int(input("Ingrese numero de estudiante: "))
estudiante = []
for datos in range(numero):
    nombre = input("Ingrese el nombre: ")

    notas = []

    for i in range(3):
        nota = int(input(f"Ingrese nota {i+1}: "))
        notas.append(nota)
    promedio = sum(notas) / len(notas)
    estudiantes = {
        "nombre": nombre,
        "notas" : nota,
        "promedio" : promedio
    }
    estudiante.append(estudiantes)

print(estudiantes)