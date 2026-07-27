# verifica si la contraseña colocada acierta al primer
# intento o al decimo

clave = ""
while clave != "python":
    clave = input("Ingrese la clave: ")
print("bienvenido")

# ejemplo 2 
# Usando CONTINUE
numero = 0
while numero < 10:
    numero += 1
    if numero == 5:
        continue
    print(numero)


# ejemplo 3
# Usando BREAK
numero = 1
while True:
    if numero == 6:
        break
    print(numero)
    numero +=1 


# ejemplo 4
# numero pares

numero = 2
while numero <= 20:
    print(numero)
    numero +=2