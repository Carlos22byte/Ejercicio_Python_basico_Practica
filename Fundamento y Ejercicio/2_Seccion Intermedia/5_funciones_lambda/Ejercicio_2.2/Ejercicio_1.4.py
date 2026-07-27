# filtrar edades 
edades = [15, 18, 22, 17, 30, 16, 40, 25]

# Utiliza filter() para obtener únicamente las edades iguales o mayores a 18.

mayor_edad = filter(lambda edad:edad >= 18, edades)
print(list(mayor_edad))
