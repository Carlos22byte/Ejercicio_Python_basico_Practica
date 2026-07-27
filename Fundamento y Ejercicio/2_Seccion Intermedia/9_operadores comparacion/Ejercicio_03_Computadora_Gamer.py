# Ejercicio 4: Computadora Gamer
# Crea variables para:
# Procesador
# Memoria RAM
# Almacenamiento SSD
# Precio

# Muestra toda la información.
# Compara:
# ¿La RAM es mayor o igual a 16?
# ¿El SSD es mayor que 512?
# ¿El precio es menor que 1500?

procesador = "core i3"
memoria_ram = 32
almacenamiento = 500
precio = 70

# comparar
ver = memoria_ram >= 16
ver1 = almacenamiento > 512
ver2 = precio < 1500

print(f"su ram: {ver}, almacenamiento: {ver1} GB, su precio final $: {ver2}")
