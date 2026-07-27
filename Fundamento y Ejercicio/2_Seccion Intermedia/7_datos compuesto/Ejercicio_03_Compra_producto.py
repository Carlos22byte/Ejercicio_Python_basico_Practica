# Crea variables para:
# Nombre del producto
# Precio
# Cantidad

# Calcula:
# Subtotal
# IVA (15%)
# Total a pagar

# Muestra todos los resultados.

# Realiza comparaciones:
# ¿La cantidad es mayor que 10?
# ¿El precio es igual a 50?

nombre_producto = "Laptop lenovo gh 19"
precio = 4.300
cantidad = 3

# calculamos
subtotal= precio *  cantidad
print("mostrar el subtotal: ", subtotal)

iva = subtotal * 0.15
print("mostrar iva", iva)

total = subtotal+ iva
print(total)
