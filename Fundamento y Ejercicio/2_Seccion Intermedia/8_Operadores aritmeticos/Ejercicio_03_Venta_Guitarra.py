# Ejercicio 6: Venta de una Guitarra

# Crea variables:
# Marca
# Precio
# Descuento

# Calcula:
# Precio con descuento
# IVA
# Total final

# Muestra todos los resultados.
# Compara:
# ¿El precio final es mayor que 500?
# ¿El descuento es igual a 50?

marca = "hola"
precio = 3.000
descuento = 20

resultado = precio * 0.20
iva = resultado * 0.15
total_final = resultado + iva

# mostrar 
print(resultado)
print(iva)
print(total_final)

compara = total_final > 500
print(compara)

compara1 = descuento == 50
print(compara1)