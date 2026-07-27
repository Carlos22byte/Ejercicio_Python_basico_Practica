# Inventario Simple
# Crear una lista vacía llamada productos.
# Agregar 5 productos con append().
# Insertar un producto en una posición específica.
# Eliminar un producto con remove().
# Eliminar el último producto con pop().
# Ordenar la lista con sort().
# Invertirla con reverse().
# Mostrar el inventario final.

producto = ["Teclado", "mouse", "monitores", "procesadores", "laptop"]

# aqui vamos agregar productos con APPEND
producto.append("apple")
producto.append("USB")
producto.append("Bacteria")
producto.append("cargador")
producto.append("tintas")
# print("mostrado los 5 producto: ",producto)

# mostrar la posicion del producto INSERT
producto.insert(3, "ventilador")
# print("producto agregado en la posicion:", producto)

# elminar un producto con REMOVE
producto.remove("laptop")
# print(producto)

# eliminar el ultimo producto POP
producto.pop(-2)
# print("Producto eliminador:",producto)

# ordenar los producto SORT
producto.sort()
# print(producto)

# poner los producto en reverse
producto.reverse()
# print(producto)

# mostrar el inventario final
print(producto)