# Tema: Variables + Operadores + If - Else
# Guarda:
# Nombre del cliente
# Nombre del celular
# Precio del celular
# Cantidad comprada

# Calcula:
# Paso 1
# Subtotal = Precio × Cantidad
# Paso 2

# Si el subtotal es mayor o igual a 500 dólares:
# Aplicar descuento del 8%

# Caso contrario:

# No aplicar descuento
# Paso 3

# Calcula el valor después del descuento.

# Subtotal_Descuento = Subtotal - Descuento
# Paso 4

# Calcula el IVA del 15%.

# IVA = Subtotal_Descuento × 15%
# Paso 5

# Calcula el total a pagar.

# Total = Subtotal_Descuento + IVA
# Mostrar:
# ========================
# FACTURA DE COMPRA
# ========================

# Cliente:
# Producto:
# Cantidad:
# Subtotal:
# Descuento:
# IVA:
# Total a pagar:

nombre_cliente = input("Ingrese el nombre del cliente: ")
celular = input("Ingrese el celular del cliente: ")
precio = float(input("Ingrese el precio: "))
cantidad_comprada = int(input("Ingrese la cantidad: "))

subtotal = precio * cantidad_comprada

if subtotal >= 500:
    print("Aplicar descuento del 8%")
    descuento = subtotal * 0.08
else:
    print("no aplicar descuento")
    descuento = 0
    
subtotal_descuento = subtotal - descuento
iva = subtotal_descuento * 0.15
total_pagar = subtotal_descuento + iva

print(f"su nombre: {nombre_cliente}, celular: {celular}, precio celular: {precio}, cantidad: {cantidad_comprada}")
print(f"subtotal: {subtotal:.2f}")
print(f"Descuento: {descuento:.2f}")
print(f"subtotal_descuento: {subtotal_descuento:.2f}")
print(f"iva: {iva:.2f}")
print(f"total_pagar: {total_pagar:.2f}")