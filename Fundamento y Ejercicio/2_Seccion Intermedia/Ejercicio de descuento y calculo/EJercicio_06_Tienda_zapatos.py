# Ejercicio 1: Tienda de Zapatos

# Tema: If - Else

# Guarda:
# Nombre del zapato
# Precio
# Cantidad

# Calcula:
# Subtotal = Precio × Cantidad

# Si el subtotal es mayor a 150 dólares:

# Aplica descuento del 10%
# Calcula:

# Descuento
# Total a pagar

# Muestra todos los resultados.
nombre_zapato = "adidas"
precio = 200
cantidad = 4

subtotal = precio * cantidad
if subtotal > 150:
    print("aplicar el descuento de 10")
    descuento = subtotal* 0.10
    total = subtotal - descuento
    print(descuento)
    print(total)
else:
    print("no tendria descuento")
