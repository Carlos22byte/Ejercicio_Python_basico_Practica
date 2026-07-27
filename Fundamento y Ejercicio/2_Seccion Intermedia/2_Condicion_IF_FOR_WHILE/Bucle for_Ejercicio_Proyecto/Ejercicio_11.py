# 11. Recorrer una tupla de notas y calcular el promedio.

calificaciones = []

for i in range(4):
    nota = int(input(f"Ingrese las {i+1}notas: "))
    calificaciones.append(nota)

calificaciones = tuple(calificaciones)
# agregar el examen 
examen = float(input("Ingrese su examen: "))

# calculamos las notas
total_notas = sum(calificaciones)/4

# sumar el promedio
promedio = (total_notas + examen) /2

if promedio >=10:
    print("aprueba el cursos")
else:
    print("reprueba el curso")


# mostrar por pantall
print(f"notas: {calificaciones}")
print(f"examen: {examen}")
print(f"total notas: {total_notas}")
print(f"total promedio: {promedio}")