# Tema: If - Else

# Guarda:
# Nombre del videojuego
# Precio
# Cantidad

# Calcula:
# Subtotal = Precio × Cantidad

# Si el subtotal es mayor o igual a 100 dólares:
# Aplica descuento del 5%

# Calcula:
# Descuento
# Total a pagar

# Muestra:
# Producto
# Subtotal
# Descuento
# Total


nombre_juego = "call of duty"
precio = 10
cantidad = 5

subtotal = precio * cantidad

if subtotal >= 100:
    print("Aplicar un descuento de 5%")
    descuento = subtotal * 0.05
    total_apagar = subtotal - descuento
    print("descuento", descuento)
    print("total apagar", total_apagar)
else:
    print("no tiene descuento")