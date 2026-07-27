# Tema: Todo lo aprendido
# Guarda:
# Cliente
# Producto
# Precio
# Cantidad

# Calcula:
# Paso 1
# Subtotal = Precio × Cantidad

# Paso 2
# Si el subtotal supera 200 dólares:
# Descuento 10%
# Paso 3

# Calcula el IVA del 15%.
# Paso 4

# Muestra:
# Cliente
# Producto
# Cantidad
# Subtotal
# Descuento
# IVA
# Total a pagar

cliente = input("Ingrese el cliente: ")
producto = input("Ingrese el nombre del producto: ")
precio = float(input("Ingrese el precio: "))
cantidad = int(input("Ingrese la cantidad del producto: "))

# calcular paso 1
subtotal = precio * cantidad

# paso 2:
if subtotal > 200:
    print("tiene un descuento de 10%")

    descuento = subtotal * 0.10
    subtotal_descuento = subtotal - descuento
    iva = subtotal_descuento * 0.15
    total_apagar = subtotal_descuento + iva
else:
    print("no tendra un descuento")
    descuento = 0
    iva = subtotal * 0.15
    total_apagar = subtotal + iva

print(f"mostrar el cliente, {cliente}")
print(f"Mostrar el producto, {producto}")
print(f"Mostrar la cantidad, {cantidad}")
print(f"mostrar el subtotal, {subtotal}")
print(f"mostrar el descuento, {descuento}")
print(f"total pagar, {total_apagar}")



