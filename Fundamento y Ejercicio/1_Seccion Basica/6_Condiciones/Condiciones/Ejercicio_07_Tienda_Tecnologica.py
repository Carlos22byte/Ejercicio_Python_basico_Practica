# Guarda:
# Precio
# Stock

# Mostrar:
# Producto disponible

# si:
# Precio mayor a 0
# Stock mayor a 0

# 📌 Practicarás:
# and

precio = 45
stock = 80
producto = "laptop gamers GL16"

# CUANDO TIENE UN VALOR FALSO TODO SE HACE FALSO EN AND
print(f"la maquina: {producto}, su precio: {precio}, su stock{stock}")

# stock <=0 -> se hace compra si hay cero producto o menos
if precio >= 0 and stock <= 0:
    print("se hace compra")
else:
    print("no se hace compra")