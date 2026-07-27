# Guarda:
# Cliente
# Producto
# Precio
# Cantidad
# Calcula:
# Subtotal = Precio × Cantidad
# Condición:

# Si el subtotal es mayor a $100:

# Descuento = 5%

# Caso contrario:

# Descuento = 0
# Después calcula:
# Subtotal_Descuento = Subtotal - Descuento
# IVA = Subtotal_Descuento × 15%
# Total = Subtotal_Descuento + IVA
# Mostrar:
# Cliente
# Producto
# Subtotal
# Descuento
# IVA
# Total

cliente = input("Ingrese el nombre del cliente: ")
producto = input("Nombre del producto: ")
precio = float(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad: "))

subtotal = precio * cantidad

if subtotal > 100:
    print("tendra su descuento 5%")
    descuento = subtotal * 0.05
else:
    print("no tendra descuento")
    descuento = 0
    
subtotal_descuento = subtotal - descuento
iva = subtotal_descuento * 0.15
total = subtotal_descuento + iva

print("cliente: ", cliente)
print("producto: ", producto)
print("subtotal: ", subtotal)
print("descuento: ", descuento)
print("iva:", iva)
print("total:", total)
