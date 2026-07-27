# Tema: If - Else

# Guarda:
# Nombre del producto
# Precio
# Cantidad

# Calcula:
# Subtotal = Precio × Cantidad

# Si el subtotal es mayor a 100 dólares:
# Aplica descuento del 5%

# Calcula:
# Descuento
# Total a pagar

nombre_producto = "fideo instataneo"
precio = 40
cantidad = 5
subtotal = precio * cantidad

if subtotal > 100:
    descuento = subtotal * 0.05
    total_pagar = subtotal - descuento
    print("Aplica descuento del 5%", descuento)
    print("su total pagar", total_pagar)
else:
    print("no aplica descuento")
    print("total a pagar", subtotal)