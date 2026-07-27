# numero positivo o negativo
# pide un numero al usuario
# Si es mayor que 0 → "Positivo"
# Si es menor que 0 → "Negativo"
# Si es 0 → "Es cero"

numero = int(input("Ingrese un numero: "))
if numero > 0:
    print("positivo")
elif numero < 0:
    print("negativo")
elif numero == 0:
    print("es igual le numer")