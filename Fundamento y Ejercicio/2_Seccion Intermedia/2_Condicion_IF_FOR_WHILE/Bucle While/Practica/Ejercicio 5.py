# Suma todos.
# Termina cuando escriban:
# -1
# No sumes el -1.

suma = 0

while True:
    numero = int(input("Ingrese un numero: "))

    if numero < 0:
        break

    suma += numero
print("la suma es: ",suma)