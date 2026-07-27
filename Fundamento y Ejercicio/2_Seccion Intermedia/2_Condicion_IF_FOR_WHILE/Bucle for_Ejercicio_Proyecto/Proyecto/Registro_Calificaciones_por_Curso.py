# Objetivo

# Crear un programa que registre estudiantes y calcule su estado 
# (aprobado o reprobado).

# 📌 Requisitos
# 1. Pedir cuántos estudiantes se registrarán

# 2. Para cada estudiante pedir:
# Nombre
# Nota 1
# Nota 2
# Nota 3

# 3. Calcular el promedio
# promedio = (nota1 + nota2 + nota3) / 3

# 4. Definir estado del estudiante:
# Si promedio >= 7 → "APROBADO"
# Si no → "REPROBADO"

cantidad_estudiantes = int(input("Ingrese el numero de estudiante: "))
estudiantes = [] #guarda todo los estudiante completo no solo nombres

for datos in range(cantidad_estudiantes):
    nombre_estudiante = input("Ingrese el nombre del estudiante: ")
    
    notas = [] # esta lista se crea solo para ese estudiante

    for dat in range(3): #llena las notas de ese estudiante
        nota = int(input(f"Ingrese las notas del estudiante: {datos+1}"))
        notas.append(nota)
        # estudiantes.append(estudiante)

        
    promedio = sum(notas)/ 3

    #definiar los estadoss
    if promedio >= 7:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    # permite a juntar todos
    estudiante = {
        "nombre": nombre_estudiante,
        "notas" : notas,
        "promedio" : promedio,
        "estado" : estado
        }

    estudiantes.append(estudiante) #guarda la lista principal
    
        

for inf in estudiantes:
    print("nombre", inf["nombre"])
    print("notas",inf["notas"])
    print("promedio", inf["promedio"])
    print("estado", inf["estado"])
    