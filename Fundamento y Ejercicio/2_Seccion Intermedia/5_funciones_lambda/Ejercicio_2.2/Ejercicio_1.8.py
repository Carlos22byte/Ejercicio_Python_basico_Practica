# Sistema de Biblioteca

# Una biblioteca tiene registrados los siguientes años de publicación 
# de varios libros

# Se solicita:

# Utilizar filter().
# Utilizar una función lambda.
# Obtener únicamente los libros publicados desde el año 2010 en adelante.
# Convertir el resultado utilizando list().

anios = [
    1998,
    2005,
    2018,
    1995,
    2020,
    2010,
    1980,
    2023
]

años = filter(lambda x:x >= 2010, anios)
print(f"publicado del año 2010: {list(años)}")
