# Tema: Listas + Comparación

# Crea una lista con productos tecnológicos.

# Muestra:
# Lista completa
# Primer producto
# Último producto

# Comprueba:
# ¿Tiene exactamente 8 productos?
# ¿Tiene más de 5 productos?

producto = ["laptop", "pc", "mouse", "teclado", "USB", "monitores", "CPU", "Procesadores"]

# mostrar
print(producto)
print(producto[0])
print(producto[-1])

compobrar = len(producto) == 8
print(compobrar)

compobrar1 = len(producto) >= 5
print(compobrar1)