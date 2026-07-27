# Tema: If - Else + IVA

# Guarda:
# Nombre del producto
# Precio
# Cantidad

# Calcula:
# Subtotal = Precio × Cantidad

# Si el subtotal es mayor a 500 dólares:
# Aplica descuento del 8%

# Después calcula:
# IVA = 15%

# Finalmente calcula:
# Total a pagar

# Muestra:
# Producto
# Subtotal
# Descuento
# IVA
# Total a pagar

nombre_producto = "monitor ASUS"
precio = 600
cantidad = 10

subtotal = precio * cantidad
if subtotal > 500:
    print("Aplica descuento del 8%")
    descuento = subtotal * 0.08
    subtotal_descuento = subtotal - descuento
    iva = subtotal_descuento * 0.15
    total_apagar = subtotal_descuento + iva
    print("resultados", descuento, iva, total_apagar)
else:
    print("no aplica descuento")
