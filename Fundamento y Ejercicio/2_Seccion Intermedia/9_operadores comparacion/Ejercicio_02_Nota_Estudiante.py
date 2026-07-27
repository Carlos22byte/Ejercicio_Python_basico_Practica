# Crea tres variables con notas:
# Nota 1
# Nota 2
# Nota 3

# Calcula:
# Suma de las notas.
# Promedio de las notas.

# Luego muestra:
# La suma.
# El promedio.
# El resultado de comparar si la Nota 1 es mayor que la Nota 2.
# El resultado de comparar si la Nota 3 es diferente de la Nota 1.

nota1 = float(input("Ingrese su nota1: "))
nota2 = float(input("Ingrese su nota2: "))
nota3 = float(input("Ingrese su nota3: "))

suma = nota1 + nota2 + nota3
promedio = suma / 3

print(promedio)
print(suma)

# comprar las notas 1 es mayor nota 2
comprar1 = nota1 > nota2
print(comprar1)

# comparar si la nota 3 es diferente de la nota1
comprar2 = nota3 != nota1
print(comprar2)