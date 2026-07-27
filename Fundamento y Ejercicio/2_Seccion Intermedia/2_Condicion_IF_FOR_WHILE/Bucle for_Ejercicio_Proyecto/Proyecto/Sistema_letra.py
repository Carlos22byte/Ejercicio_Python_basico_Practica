# ✔ Sistema de notas con letras
# 🧾 Reglas:
# A = 9 a 10
# B = 8 a 8.9
# C = 7 a 7.9
# # F = menos de 7

calificaciones = []
for i in range(4):
    notas = int(input(f"Ingrese las {i+1}notas: "))
    calificaciones.append(notas)

# mostrar el examen
examen = float(input("Ingrese el examen: "))

# mostrar la notas
promedio_notas = sum(calificaciones)/ 4

# mostrar el promedio
mostra_promedio = (promedio_notas + examen) /2

# mostrar la condiciones
if promedio_notas >= 9:
    letra = "A"
elif promedio_notas >= 8:
    letra = "B"
elif promedio_notas >= 7:
    letra = "C"
else:
    letra = "F"

