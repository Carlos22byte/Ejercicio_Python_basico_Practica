# Tema: Variables + Operadores aritméticos + If

# Una tienda vende camisetas.

# Guarda:
# Nombre de la camiseta
# Precio

# Si el precio es mayor a 50 dólares:
# Aplica descuento del 10%

# Calcula:
# Valor del descuento
# Precio final
# Si no supera los 50 dólares:

# No aplica descuento

# Muestra el precio final.

nombre_camiseta = "blue"
precio = 200

if precio > 50:
    descuento = precio * 0.10
    precio = precio - descuento
    print("su precio: ", precio)
    print("Aplica descuento de 10%")
else:
    print("No aplica descuento")
    print("Precio final", precio)

# FOrmula recordar
# Descuento = precio * porcentaje
# precio_final = descuento - precio

# precio_final = precio - descuento
# total_iva = precio + iva