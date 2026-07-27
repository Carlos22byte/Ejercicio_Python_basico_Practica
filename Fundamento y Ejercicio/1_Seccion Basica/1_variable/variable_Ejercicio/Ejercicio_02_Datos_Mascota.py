# Crea variables para almacenar:

# Nombre de la mascota
# Edad
# Peso
# Tipo de animal

# Muestra toda la información en pantalla.

# Además:
# Compara si la edad es mayor que 5.
# Compara si el peso es igual a 10.

# Muestra los resultados de las comparaciones usando print().

mascota = input("Ingrese el nombre de la mascota: ")
edad = int(input("Ingrese la edad de la mascota: "))
peso = float(input("Ingrese el peso de la mascota: "))
tipo_animal = input("Ingrese el tipo de animal: ")

# presentar por pantalla
print(f"Mascota es: {mascota}, y su edad: {edad},  su peso: {peso}, tipo de animal: {tipo_animal}")

# tipo comparacion entre el edad si es mayor que 5
resultado = edad >= 5
print("es mayor" ,resultado)

# compara si el peso igual a 10
compara = peso == 10
print("es igual a:", compara)


