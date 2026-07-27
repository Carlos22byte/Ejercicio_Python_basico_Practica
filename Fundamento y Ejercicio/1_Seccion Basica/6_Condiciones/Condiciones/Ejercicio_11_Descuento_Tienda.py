# Ejercicio 2: Descuento en Tienda

# Tema: Operadores aritméticos + Condicionales
# Guarda:
# Nombre del producto
# Precio

# Si el precio es mayor a 100:
# Aplica descuento del 10%

# Calcula el nuevo precio.

# Caso contrario:
# No aplica descuento

nombre_producto  = "pollos"
precio = 200


if precio > 100:
    descuento = precio * 0.10
    precio_nuevo = precio - descuento
    print("Aplica descuento del 10%")
    print("precio nuevo", precio_nuevo)
else:
    print("no aplica descuento")

