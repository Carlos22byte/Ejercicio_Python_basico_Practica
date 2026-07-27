# Tema: If + And

# Guarda:
# Producto
# Precio
# Stock

# Si:
# Precio mayor a 0
# Y
# Stock mayor a 0

# Mostrar:
# Producto disponible para la venta

# Caso contrario:
# Producto no disponible
# Además calcula:

# IVA = 15%
# Precio final con IVA
producto = input("Ingrese el nombre del producto: ")
precio = float(input("Ingrese el precio: "))
stock = int(input("Ingrese el stock: ")) #unidad disponible

if precio >0 and stock >0:
    print("producto disponible para la venta")
    iva = precio * 0.15
    total_final = precio + iva
else:
    print("producto no disponible")
    iva = 0
    total_final = 0

    
print("producto", producto)
print("precio", precio)
print("stock", stock)
print("iva", iva)
print("total", total_final)
