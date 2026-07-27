# Guarda:
# Cliente
# Computadora
# Precio
# Cantidad
# Calcula:
# Subtotal = Precio × Cantidad
# Condiciones:

# Si el subtotal es mayor o igual a $1000:
# Descuento = 12%

# Si no:
# Descuento = 0
# Después:
# Subtotal_Descuento = Subtotal - Descuento
# IVA = 15%
# Total = Subtotal_Descuento + IVA
# Mostrar:

# Toda la factura.

cliente = input("Ingrese el nombre del cliente: ")
computadora = input("Ingrese el nombre de la computadora: ")
precio = float(input("Ingrese el precio: "))
cantidad = int(input("Ingrese la cantidad: "))

subtotal = precio * cantidad

if subtotal >= 1000:
    print("tendra un descuento 12%")
    descuento = subtotal * 0.12

else:
    print("No tendra un descuento")
    descuento = 0
subtotal_descuento = subtotal - descuento
iva = subtotal_descuento * 0.15
total = subtotal_descuento + iva

print(f"cliente: {cliente}, producto: {computadora}, su precio: {precio}, su cantidad: {cantidad}")
print(subtotal)
print(precio)
print(cantidad)
print(subtotal)
print(iva)
print(total)

