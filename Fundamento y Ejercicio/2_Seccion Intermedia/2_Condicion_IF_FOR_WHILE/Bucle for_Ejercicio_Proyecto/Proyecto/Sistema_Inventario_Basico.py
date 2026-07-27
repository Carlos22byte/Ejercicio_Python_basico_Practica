# Crear un programa que registre varios productos y muestre un resumen al finalizar.

# Requisitos
# 1. Preguntar:
# ¿Cuántos productos desea registrar?
# 2. Para cada producto pedir:
# Nombre del producto
# Precio
# Cantidad
# 3. Calcular:
# Total del producto = Precio × Cantidad
# 4. Crear un diccionario

# Debe quedar parecido a esto:

numero_producto = int(input("ingrese el numero de producto desea: "))
productos = []
total_inventario = 0

for datos in range(numero_producto):
    # ingresar los datos a pedir
    nombre_producto = input(f"Ingrese el nombre del producto {datos+1}: ")
    precio_producto = float(input("Ingrese el precio del producto: "))
    cantidad_producto = int(input("Ingrese la cantidad el producto: "))

    total_producto = precio_producto * cantidad_producto

    # vamos a crear un diccionario
    producto = {
        "nombre":nombre_producto,
        "precio" : precio_producto,
        "cantidad" : cantidad_producto,
        "total" : total_producto
    }
    productos.append(producto)

    total_inventario += total_producto

# mostrar los resultado
for producto in productos:
    print("nombre", producto["nombre"])
    print("precio", producto["precio"])
    print("cantidad", producto["cantidad"])
    print("total", producto["total"])



