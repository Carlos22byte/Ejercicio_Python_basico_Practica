# Contexto

# Una tienda vende computadoras a sus clientes.

# Solicita:
# Cliente
# Computadora
# Marca
# Precio
# Cantidad
# Guarda los datos en un diccionario.


# Calcula:
# Subtotal = Precio × Cantidad
# Condición:

# Si el subtotal es mayor o igual a $1500:

# Descuento = 12%

# Caso contrario:

# Descuento = 0
# Después:
# Subtotal_Descuento = Subtotal - Descuento

# IVA = Subtotal_Descuento × 15%

# Total = Subtotal_Descuento + IVA


# Métodos de cadena:
# Cliente → Capitalize
# Marca → Upper
# Mostrar
# Cliente
# Computadora
# Marca
# Subtotal
# Descuento
# IVA
# Total


# cliente
cliente = input("Ingrese el nombre del cliente: ")
computadora = input("Ingrese el nombre Computadora: ")
marca = input("Ingrese la marca: ")
precio = float(input("Ingrese el precio: "))
cantidad = int(input("Ingrese la cantidad: "))

# guardar datos en el diccionario
datos = {
    "cliente" : cliente,
    "computadora" : computadora,
    "marca" : marca,
    "precio" : precio,
    "cantidad" : cantidad
}

# calculamos
subtotal = precio * cantidad

# condicion:
if subtotal >= 1500:
    print("Tendra un descuento del 12%")
    descuento = subtotal * 0.12
    print(f"Su descuento es: {descuento}")
else:
    print("no tiene descuento")
    descuento = 0

subtotal_descuento = subtotal - descuento
iva = subtotal_descuento  * 0.15
total = subtotal_descuento // 1000 + iva

# metodo de cadena
cliente = cliente.capitalize()
marca = marca.upper()

# mostrar
print("\n ---datos del cliente----")
print(f"cliente: {cliente}")
print(f"computadora: {computadora}")
print(f"marca: {marca}")
print(f"su subtotal: {subtotal}")
print(f"descuento {descuento}")
print(f"el iva: {iva}")
print(f"Total: {total}")