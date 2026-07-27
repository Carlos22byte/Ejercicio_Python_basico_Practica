# Ejercicio 3: Tienda Gamer
# Guarda:
# Cliente
# Producto
# Precio
# Cantidad
# Es VIP (True o False)

# Ejemplo:
# vip = True
# Calcula:
# Subtotal = Precio × Cantidad
# Condición 1

# Si el subtotal es mayor o igual a $500:
# Descuento = 10%

# Caso contrario:
# Descuento = 0
# Condición 2

# Si el cliente es VIP:
# Bono adicional = $20

# Caso contrario:
# Bono = 0
# Después calcula:
# Subtotal_Descuento = Subtotal - Descuento
# IVA = Subtotal_Descuento × 15%
# Total = Subtotal_Descuento + IVA - Bono

# Mostrar:
# Cliente
# Producto
# Subtotal
# Descuento
# Bono VIP
# IVA
# Total a pagar

cliente = input("Ingrese el nombre del cliente: ")
producto = input("Ingrese el nombre del producto: ")
precio = float(input("Ingrese el precio: "))
cantidad = int(input("Ingrese la cantidad: "))

vip = True

subotal = precio * cantidad

if subotal >= 500:
    print("tendra descuento de 10%")
    descuento = subotal * 0.10
else:
    descuento = 0

if  vip:
    print("tendra un bono adicional = $20")
    bono= 20
else:
    bono = 0
subtotal_descuento = subotal - descuento
iva = subtotal_descuento * 0.15
total = subtotal_descuento + iva - bono

print(cliente, producto, precio, cantidad)
print(subotal)
print(bono)
print(iva)
print(total)    

