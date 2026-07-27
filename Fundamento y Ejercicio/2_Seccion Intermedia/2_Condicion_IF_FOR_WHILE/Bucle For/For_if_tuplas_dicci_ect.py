# para identificar par y impar varias formas 
# %2 permite ser el residuo


# primera forma 
# for numero in range(1,20):
#     print("numero pares o impartes", numero)

# # 

# segunda forma con if y input / for
numeros = int(input("Ingrese un numero: "))

for numero in range(1):
    if numero %2 == 0:
        print("numero esa par")
    else:
        print("el numero es impar")


# tercera forma con lista
numero = [1,12,41,20]

for datos in numero:
    if datos %2 == 0:
        print("es parte", datos)
    else:
        print("es impar", datos)

# ahora con tuplas
numero = (12, 10, 60, 5)
for datos in numero:
    if datos %2 == 0:
        print("es numero par: ",datos)
    elif datos %2 !=0:
        print(" es impar", datos)

# ingresada por un usuario cuando una lista es vacia
numeros = []

# range cuanto numero va colocar cuando el usuario quiere ingresar y cuando la lista es vacia
for i in range(3):
    numero = int(input("Ingrse un numero: "))
    numeros.append(numero)

for numero in numeros:
    if numero %2 == 0:
        print("numero es par", numero)
    else:
        print("es impart", numero)


# ahora vamos con los mismo que es tupla q un poco diferente
# tuplas creada por una lista
numero = []
for i in range(4): #cuando el usuario debera 4 veces cuando son lista o tuplas vacia
    numeros = int(input("Ingrese un numero: "))
    numero.append(numeros)

tupla_creada = tuple(numero)

for numero in tupla_creada:
    if numero %2 == 0:
        print(f"es par, {numero}")
    else:
        print(f"es impar, {numero}")