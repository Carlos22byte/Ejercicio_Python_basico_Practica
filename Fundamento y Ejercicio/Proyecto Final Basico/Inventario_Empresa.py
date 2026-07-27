# Contexto

# La empresa TechSolutions registra productos.

# Solicita:
# Nombre producto
# Marca
# Precio
# Stock
# Guarda en un diccionario.
# Lista

# Crear una lista vacía llamada:
# accesorios = []

# Agregar:
# Mouse
# Teclado
# Monitor
# USB
# Validación

# Si:
# Precio > 0
# Y
# Stock > 0

# Mostrar:
# Producto disponible

# Caso contrario:
# Producto no disponible
# IVA
# IVA = Precio × 15%
# Precio_Final = Precio + IVA

# Métodos de listas
# Agregar accesorios.
# Eliminar uno con pop().
# Ordenar con sort().
# Mostrar
# Producto
# Marca
# Precio
# Stock

# IVA
# Precio Final

# Lista de accesorios

nombre_producto = input("ingrese el nombre del producto: ")
marca = input("ingrese la marca del producto: ")
precio = float(input("ingrese el precio del producto: "))
stock = int(input("ingrese el stock del producto: "))

# guardar datos en un diccionario
producto = {
    "nombre" : nombre_producto,
    "marca" : marca,
    "precio" : precio,
    "stock" : stock
}

# crear una lista vacia
accesorios = []

# agregar
accesorios.append("Mouse")
accesorios.append("teclado")
accesorios.append("monitor")
accesorios.append("USB")

# VALIDACION
if precio > 0 and stock > 0:
    print("Producto disponible")
else:
    print("producto no disponible")

# iva
iva = precio * 0.15
precio_final = precio + iva

# agregar accesorios
# metodos lista
accesorios.insert(2, "Mouse")

# eliminar uno con pop()
accesorios.pop(2)

# ordenar con sort()
accesorios.sort()

# mostrar
print("producto:", producto["nombre"])
print("marca:", producto["marca"])
print("precio:", producto["precio"])
print("stock:", producto["stock"])
print("iva:", iva)
print("accesorios:", accesorios)
print("precio final:", precio_final)