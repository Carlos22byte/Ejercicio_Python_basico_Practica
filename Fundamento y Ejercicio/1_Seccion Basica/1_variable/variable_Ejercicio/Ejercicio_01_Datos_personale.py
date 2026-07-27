# Crea un programa que:
# Guarde en variables:
# Nombre
# Edad
# Estatura
# ¿Es estudiante? (Sí o No)
# Muestre todos los datos en pantalla.
# Compare si la edad es mayor o igual a 18 años e indique si es mayor de edad.

nombre = "carlos"
edad = 9
estatura = 1.70

datos = input("es estudiante si / no: ")

print(f"Mi nombre es : {nombre} mi edad es: {edad} y mi estatura es: {estatura}")

if edad >= 18:
    print("es mayor de edad")
else:
    print("es menor de edad")