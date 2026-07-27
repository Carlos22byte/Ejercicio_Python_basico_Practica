# Crear las siguientes funciones utilizando únicamente lambda.
# a)Calcular el cuadrado de un número.
# *2 duplicado el valor, **2 calcula el cuadrado
numero = 4
cuadrado = lambda numeros:numeros ** 2
# print("cuadrado de un numero: ",cuadrado(numero))


# b)Calcular el cubo de un número.
numeros = [12] 
# ¿Qué pasa?
# 12 % 20 = 12
# 12 == 0 → False

elvar_cubo = lambda x:x ** 3
# puedo hacer de otro metodo
# print("numero elevado al cubo: ",elvar_cubo(numero))

# solo toma los numero multiplicado de 20
elevar_cubo = [n ** 3 for n in numeros if n % 40 == 0]
# print("numero elavado al cuboA: ", elevar_cubo)



# c)Calcular el área de un rectángulo.
# Fórmula / base × altura
base = 10
altura = 5
area_rectangulo = lambda b,a: (b * a) /2
# print("resultado el area rectangulo: ", area_rectangulo(base, altura))


# d)Calcular el descuento de un producto.
# Parámetros: precio , porcentaje
#  cuando queremos calcular porcentaje siempre divide para 100
precio = 23.12
porcentaje = 12

descuento_producto = lambda precio, porcentaje: (precio * porcentaje) / 100
print(descuento_producto(precio,porcentaje))



# e)Determinar si un número es par.


x = "5"
print( x * 2)