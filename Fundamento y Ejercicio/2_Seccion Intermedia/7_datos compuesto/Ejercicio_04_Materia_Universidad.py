# Crea una lista con 6 materias.

# Muestra:
# Primera materia
# Tercera materia
# Última materia

# Calcula:
# Cantidad de materias usando len()

# Compara:
# ¿Tiene exactamente 6 materias?
# ¿Tiene más de 4 materias?

materia = ["Matematica", "lengua", "Estudio Sociales", "Ciencia Naturales", "ECA", "Ingles"]

print(materia[0])
print(materia[3])
print(materia[5])

resultado = len(materia)
print(resultado)

# comparar
compara = len(materia) == 6
print(compara)

compara1 = len(materia) > 4
print(compara1)