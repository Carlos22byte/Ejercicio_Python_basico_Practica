# 🎯 Objetivo

# Registrar estudiantes y marcar si asistieron o no a clase, luego calcular estadísticas básicas.

# 📌 REQUISITOS
# 1. Pedir cuántos estudiantes hay
# Ej: 3 estudiantes
# 2. Para cada estudiante pedir:
# Nombre
# Asistencia (Sí / No)
# 3. Guardar cada estudiante en un diccionario:
# {
#   "nombre": "Carlos",
#   "asistencia": "Si"
# }
# 4. Guardar todo en una lista:
# estudiantes = []
# 5. Al final mostrar:
# Lista completa de estudiantes
# Cuántos asistieron
# Cuántos no asistieron


# FOR estudiantes

#     pedir nombre
#     pedir asistencia

#     crear diccionario
#     guardar en lista

#     si asistencia == "Si"
#         sumar 1 a asistieron
#     si no
#         sumar 1 a no_asistieron

# FIN FOR

numero_estudiante = int(input("Ingrese el numero de estudiante: "))
estudiantes = []

# contadores
asistieron = 0
no_asistieron = 0

for datos in range(numero_estudiante):
    # ingresando los datos y asistencias
    nombre_estudiante = input(f"Ingrese el nombre del {datos+1} estudiante: ")
    asistencia = input("Ingrese la asistencia SI / NO: ")

    # diccionario 
    estudiante = {
        "nombre": nombre_estudiante,
        "asistencia" : asistencia
    }
    estudiantes.append(estudiante)

    # condiciones
    if asistencia == 'SI':
        asistieron +=1
    elif asistencia == 'NO':
        no_asistieron += 1

# mostrar los resultados;
for resul in estudiantes:
    # mostrar los resultado
    print("\n ----- Lista de estudiantes -----")
    print(f"nombre2 del estudiante: {resul["nombre"]}")
    print(f"los que asistieron: { resul["asistencia"]}")


print(f"total que asistieron: {asistieron}")
print(f"lo que nos: {no_asistieron}")
