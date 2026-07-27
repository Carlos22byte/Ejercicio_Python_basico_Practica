# Crea una lista con 5 productos:
# Mouse
# Teclado
# Monitor
# Impresora
# Parlantes

# Muestra:
# La lista completa.
# El primer producto.
# El último producto.

# Además:
# Compara si la cantidad de productos es igual a 5.
# Compara si la cantidad de productos es mayor que 3.


producto = ["Mouse", "Teclado", "Monitor", "Impresora", "Parlantes"]

# lista completa
print(producto)

# mostrar el primer producto
print(producto[0])

# mostrar el ultimo producto
print(producto[4])

# comporacion entre los productos
comparar = producto == 5
print("no es igual", comparar)

# comprar producto es mayor que 3
#len(producto)-> devuelve cuatnos elemnto tiene la lista
# len(producto)> 3 --> comprar esa cantidad con el numero 3
comparar = len(producto)> 3
print(comparar > 3)