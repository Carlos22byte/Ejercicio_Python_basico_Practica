# Tema: Listas + Condicionales
# Crea una lista con 6 videojuegos.

# Muestra:
# Primer videojuego
# Último videojuego

# Si la lista tiene más de 5 elementos:
# Colección completa

# Caso contrario:
# Colección incompleta

juego = ["call of uty", "god of war", "auto simulador", "GTA", "delta force", "Ghost"]

print(juego[0])
print(juego[-1])

# condicionales
if len(juego) >= 5:
    print("coleccion completas")
elif len(juego) <= 5:
    print("coleccion incompletas")